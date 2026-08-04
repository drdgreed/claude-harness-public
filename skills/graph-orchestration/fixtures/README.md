# orchestration_preflight.sh fixtures

Run the whole matrix:

```bash
for f in ~/.claude/skills/graph-orchestration/fixtures/*.md; do
  printf '%s => ' "$(basename "$f")"
  bash ~/.claude/skills/graph-orchestration/scripts/orchestration_preflight.sh "$f"
  printf 'exit=%s\n' "$?"
done
```

Also run the script with a **directory** as the argument (e.g. this `fixtures/`
directory itself) — expected `PREFLIGHT FAIL: spec not readable: <dir>`, exit 1,
no raw grep/awk stderr noise (proves the `-f`/`-r` guard in F8).

## Expected verdicts

| Fixture | Verdict | Exit | What it proves |
|---|---|---|---|
| `pass_small.md` | PASS | 0 | Small-form template (Part 1) passes as-is. |
| `pass_full.md` | PASS | 0 | Full-form: diamond pattern + worktree isolation declared → passes. |
| `pass_fullform_template.md` | PASS | 0 | The literal Part-1 full-form placeholder text (angle-bracket skeleton) still names a pattern (`diamond`, in the placeholder prose) and isolation (`worktree`, in the table) — dogfoods the skill's own template. |
| `pass_review_loop.md` | PASS | 0 | `review loop` (two-word phrase) still recognized as a pattern name after the F3 word-boundary fix — proves `-w` didn't break the multi-word alternative. |
| `pass_word_boundary_parallelism.md` | PASS | 0 | Section says "parallelism buys nothing" — `parallelism` must NOT match the bare-word `parallel` check (F3 word-boundary fix). No isolation required, so it passes clean. |
| `fail_missing_header.md` | FAIL | 1 | No `## Orchestration` header anywhere in the file. |
| `fail_empty_section.md` | FAIL | 1 | Header present, section body is blank. |
| `fail_no_pattern.md` | FAIL | 1 | Section is non-empty but names none of the seven recognized patterns. |
| `fail_no_isolation.md` | FAIL | 1 | Declares a `parallel` fan-out but never mentions `worktree` or `read-only`. |
| `fail_bare_parallel_word.md` | FAIL | 1 | Section reads "Explicitly NOT a parallel fan-out; a review loop is overkill here." Contains the bare word `parallel` (word-bounded, not a substring of a longer word) → the isolation check still fires and correctly FAILs since no isolation is declared. This is correct, if counterintuitive, behavior: the gate is a dumb keyword scan, not a semantic parser — it cannot tell "parallel" is being negated. Declaring fan-out words at all costs you the isolation check; if you don't mean it, don't say it. |
| `fail_header_prefix_match.md` | FAIL | 1 | Header line is `## Orchestration Notes`, not the required exact `## Orchestration`. Proves the F2 exact-match header fix (`^## Orchestration[[:space:]]*$`) rejects prefix matches. |
| `fail_unreadable_file.md` | FAIL | 1 | Regular file, `chmod 000` (owner-unreadable). Proves the F8 `[ -f ] && [ -r ]` guard fails cleanly on a permission-denied file with the standard `spec not readable` message, no raw `grep`/`awk` stderr. **Do not `chmod` this file back to readable** — the fixture *is* the permission bits, not the (empty) content. |

> **`fail_unreadable_file.md` is not in this repository, and cannot be.** Git stores only mode
> `644` or `755`, so a mode-`000` file is inherently machine-local — no clone, sync, or archive
> can carry it. Create it yourself before running the full fixture suite:
>
> ```bash
> touch fail_unreadable_file.md && chmod 000 fail_unreadable_file.md
> ```
>
> Then add it to your local `.gitignore` so it is never committed. Without it, every other
> fixture still runs; you are simply not exercising the F8 unreadable-file guard.

## Regression note: fence-awareness (F2/F7)

None of the fixtures above by themselves exercise fenced code blocks containing a
literal `## Orchestration` or `## <other header>` line — that hazard is proven
against real documents instead, because it only manifests at the scale of a real
plan/spec doc with nested fences:

- `docs/superpowers/plans/2026-07-31-graph-orchestration-skills.md` — contains a
  5-backtick outer fence wrapping 3/4-backtick nested fences (a full SKILL.md
  listing, including its own `## Orchestration` example lines). Expected:
  `PREFLIGHT FAIL: missing '## Orchestration' header` — it's a plan, not a spec,
  and every `## Orchestration`-looking line in it is fenced. If this ever flips to
  PASS, the fence-length/char tracking in the script has regressed to the naive
  "any 3+ backtick/tilde line toggles a flag" version, which breaks on nested
  fences of differing lengths.
- `docs/superpowers/specs/2026-07-31-graph-orchestration-skills-design.md` —
  has a real, unfenced `## Orchestration` section (added during final review,
  see F11). Expected: `PREFLIGHT PASS`.
