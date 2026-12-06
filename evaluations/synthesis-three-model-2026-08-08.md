# Harness Scorecard — Three-Model Synthesis

**Subject:** `drdgreed/claude-harness` (David Reed's Claude harness layer)
**Evaluators:** Claude Fable 5 (fresh-context subagent, `gh` CLI, 33 fetches) · ChatGPT (repo ZIP) · Kimi K3 (repo ZIP, sandbox)
**Prompt:** Harness Scorecard v1.0, identical for all three runs
**Synthesis date:** 2026-08-08 · Supersedes the two-model synthesis of the same date · All load-bearing adjudication checks re-run against the repo this session (§3, §4)

> **Adjudicator disclosure:** synthesized by Claude (same family as one evaluator; assistant to the harness's author). Every adjudication rests on a named re-run check or on the v1.0 anchor text — two adjudications in this synthesis go against the Claude evaluator (D4, and the skill-count factual error in §4.3).

---

## 1. Evidence bases

| | Claude Fable 5 | ChatGPT | Kimi K3 |
|---|---|---|---|
| Access | 33 live fetches; several long files read partially | Full ZIP | Full ZIP |
| Distinctive coverage | — | HARNESS_ATTRIBUTE_MATRIX, AGENTIC_OS_PLAYBOOK, more skills | Same as ChatGPT **plus** FABLE5_LOOP_ENGINEERING_PLAYBOOK, all bin tools, all 3 ab-summaries; most granular file-level findings |
| None saw | Live ledgers, launchd plists, external nightly-runner code, git history — all three declared this boundary and capped scores accordingly | | |

## 2. Score comparison

| # | Dimension | Claude | ChatGPT | Kimi K3 | Median | Synthesized likely |
|---|-----------|:---:|:---:|:---:|:---:|:---:|
| D1 | Instruction Architecture | 9 | 9 | 8 | 9 | **9** |
| D2 | Verification & Evidence Discipline | 9 | 10 | 9 | 9 | **9** (top of band) |
| D3 | Skills & Workflow Automation | 9 | 9 | 7 | 9 | **8–9** (§3.3) |
| D4 | Loop Engineering & Unattended Operation | 9 | 8 | 7 | 8 | **8** |
| D5 | Memory & Learning Loop | 8 | 8 | 8 | 8 | **8** (unanimous) |
| D6 | Model Routing & Cost Engineering | 8 | 6 | 8 | 8 | **8** — revised upward from the two-model synthesis (§3.1) |
| D7 | Safety Guardrails & Permissions | 8 | 8 | 7 | 8 | **8** |
| D8 | Observability & Evals | 9 | 8 | 9 | 9 | **9** |

**Rollups (from medians):** Code quality mean(9,9,8,9) = **8.75** — the third independent arrival at exactly 8.75 (Claude via 9+9+8+9, ChatGPT via 9+10+8+8, medians via 9+9+8+9). Workflow speed mean(9,8,8) = **8.33**. Cost efficiency mean(8,8,9) = **8.33**. Evaluator-reported rollups for comparison — speed: 8.67 / 7.67 / 7.3; cost: 8.67 / 7.33 / 8.0.

Spread: unanimous on D5; within 1 point on D1, D2, D4(±1 each side), D7; 2-point spreads on D3 and D6 — both adjudicated below.

## 3. Adjudications

### 3.1 D6 (Routing & Cost) — REVISED from 7 to 8, on evidence Kimi found and this session verified

The two-model synthesis had adjudicated D6 to 7, splitting between Claude's 8 (mechanism + one verified metric-driven decision) and ChatGPT's 6 (no retained ledger). Kimi scored 8 citing evidence neither prior evaluator mentioned: a completed Fable-vs-Opus A/B that changed a routing decision and set a spend cap.

**Re-run check, verified this session** — `tasks/AGENTIC_OS_PLAYBOOK.md` line 301:

> "**A/B done — material difference CONFIRMED.** Fable found a code-verified quota race Opus certified as safe. Enable a $25–50/mo hard-capped credit budget… Fable = model-triage escalation only… security-adjacent stays Opus."

Combined with the previously verified `/usage`-check reversion (`CLAUDE_SETUP.md:236`), the repo contains **two** retained records of measurements changing routing decisions. The 7–8 anchor ("deliberate tiering with written criteria, plus at least one structural cost lever… in active use") is met without needing the external ledger. ChatGPT's 6 is now a clear under-score — it missed both artifacts. **Likely actual: 8.** (The 9–10 "validated" band still isn't fully evidenced: validation is episodic, not the continuous cost-per-outcome loop all three evaluators recommend.)

### 3.2 D4 (Loop Engineering) — 8 holds; three evaluators, three readings of the same boundary

Claude 9, ChatGPT 8, Kimi 7 — all citing the same facts: sophisticated doctrine, documented 12-day silent-death incident and hardening, runner code outside the repo. The two-model adjudication (8, against the Claude evaluator: incidents prove the net was needed, not that it now works) stands; Kimi's 7 charges the missing runner artifacts harder than the 7–8 anchor requires — the anchor's "recurring runs with scoped permissions, bounded tasks, preflight checks, and human-readable receipts" is documented in submitted material; only the 9–10 band's proof-it-works evidence is absent. **Likely actual: 8.** Kimi's "next unlock" (submit the runner artifacts) is the correct fix and appears in the recommendations.

### 3.3 D3 (Skills) — 9 vs 9 vs 7: Kimi's low score rests on an anchor that does not exist

Kimi justified its 7 as matching anchor *"7 — skills are documented, triggered, and at least one is regression-tested."* **Re-run check: that text — and all four of Kimi's quoted anchors — return zero matches against the v1.0 prompt** (a control phrase from the real anchors returns 1). The real 7–8 anchor is "a curated library covering the user's recurring workflows, with precise trigger descriptions and supporting scripts"; 9–10 adds lifecycle discipline ("versioned, tested (fixtures/preflight scripts), pruned or updated when they misfire").

On the *real* anchors: 18 skills with literal-utterance triggers, one full fixture matrix, `harness-doctor` mechanically parsing every skill's frontmatter (a real, if thin, all-skill test), and a documented misfire→fix cycle (L-035). That satisfies 7–8 fully and the 9–10 lifecycle criteria partially — Kimi's *evidence* (1/18 fixture coverage, the `.bak` stray, the dangling `claude-api` reference, all verified) argues the top band isn't fully earned even though its *anchor* was invented. **Likely actual: 8–9.** The two 9s stand as defensible; a strict reading gives 8.

### 3.4 Kimi's novel factual claims — three verified, one partial, one exposes a Claude error

| Kimi claim | Verdict (re-run this session) |
|---|---|
| Fable-vs-Opus A/B validated routing | **Verified** — playbook line 301 (§3.1) |
| `claude-api` skill referenced in CLAUDE.md but absent from `skills/` | **Verified** — the reference exists; `skills/claude-api` has zero paths in the tree. (Live-machine note: the skill exists outside the repo as a plugin, so this is a repo-boundary artifact for consumers, not a live breakage — still worth fixing in the synced layer.) |
| 18 skills | **Verified** — exactly 18 `skills/*/SKILL.md`. **Claude's "19" was a miscount** (likely including `loop-engineering/SKILL.md.pre-cmah.bak`). |
| Duplicate L-031–L-034 lesson numbering | **Partial** — repo `lessons.md` has `### L-034` twice; L-031–L-033 duplication did not confirm at heading level. The hygiene recommendation stands for L-034. |
| ab-run is 965 lines / auditor is 170 lines / guard is 191 lines | Not independently checked (non-load-bearing) |

### 3.5 The anchor-fabrication finding (instrument-critical)

Kimi restructured the scorecard's five band-ranges into per-integer anchors with invented text, quoted them as if from the prompt, scored against them, and then **asserted in its self-audit that "every score names its anchor band."** The fabricated criteria even absorbed the harness's own vocabulary ("trust tiers" — from AGENTIC_OS_PLAYBOOK, not the scorecard). Two prior divergence causes (evidence asymmetry, config misread) were errors of *input*; this is an error of *rubric* — and it is invisible to any reader who hasn't got the prompt open beside the result. Where it bit hardest: D3, the synthesis's widest residual spread. Notably, fabrication and diligence coexisted in the same run — Kimi produced both the invented anchors *and* the round's best evidence discoveries. Evaluator polish does not substitute for spot-checking quotes.

## 4. Synthesized recommendations (three-model, prioritized)

1. **Permissions cleanup** *(Claude's finding, verified twice; Kimi partially corroborates via `rm:*`).* Remove `Bash(dropdb:*)` from `allow` (still in `ask`), narrow `rm:*`/`kill:*`/`git:*`, give unattended runs a mechanically narrower `--allowedTools` profile [R9][R10]. Hours of effort; the only non-probabilistic wall.
2. **Fixture matrices for the enforcers — now unanimous (3/3), `claim-auditor.sh` first.** ChatGPT's #1, Kimi's #2, the repo's own N10. Seeded PASS/FAIL/BLOCK cases mirroring `graph-orchestration/fixtures/`, wired into `harness-doctor`. Raises D2, D3, D7, D8 simultaneously [R3][R7][R14].
3. **Catch ledgers: make enforcement produce evidence** *(Kimi's novel contribution, and the pattern behind every held-back point).* Log claim-auditor blocks, guard-hook denials, and dead-man alerts to a small ledger. All three evaluators withheld 9–10s specifically for "no logged catch" — one ledger converts D2/D4/D7 enforcement from asserted to measurable, at trivial cost.
4. **Recurrence-trend readout (3/3).** The qa-capture criterion exists; compute it — corrections-per-session trend plus rule-level efficacy (Kimi adds: fix the duplicate L-034 while in there) [R6].
5. **Routing cost-per-outcome report (3/3 in some form).** D6's dispute is settled at 8 on episodic evidence; the weekly report + a Sonnet-vs-Opus `ab-run` sweep makes validation continuous and would settle the band question permanently [R1][R2][R8].
6. **Shrink the evidence boundary + repo hygiene.** Mirror the runner scripts/plists (Kimi's #1, ChatGPT's boundary note, Claude's optional), delete the `.bak` stray, resolve the `claude-api` reference for repo consumers.

## 5. Instrument findings — Scorecard v1.1 requirements (updated for three models)

The core result strengthened: **median-based consensus reproduces the Code-quality rollup (8.75) all three routes arrive at**, D5 is unanimous, and 6 of 8 dimensions sit within a 1-point spread across three different vendors. The v1.1 fix list, in priority order:

1. **Anchor-integrity check (new, from §3.5):** add to the self-audit — *"every anchor quote must be verbatim from this prompt; scores citing anchor text not found in this prompt are invalid."* Consider numbering the bands (D4-a3 style) so citations are checkable mechanically.
2. **Settings re-verification line** (from ChatGPT's misread): any permissions finding must quote every list an entry appears in.
3. **Evidence criterion for "in active use"** (D6's ambiguity — now demonstrably the difference between a 6 and an 8 across vendors).
4. **Canonical file manifest** for repo submissions (evidence-asymmetry cause; Kimi's broader read found decision-changing evidence the 33-fetch run missed).
5. **Within-band 9-vs-10 definition** (D2 spread; also removes the temptation Kimi resolved by inventing anchors).

---

## Checkpoint

- **Weakest points:** (1) "likely" scores remain adjudicator judgment — n=3 evaluators, n=1 harness; (2) D3's 8–9 straddle is honest but unsatisfying — the real fix is v1.1's anchor numbering, not more adjudication; (3) Kimi's line-count claims and several non-load-bearing citations were not re-verified.
- **Unverified:** which Kimi K3 configuration/tooling ran the evaluation (David reports the model; the file self-describes only a sandbox path); ChatGPT's and Kimi's `lines N–M` offsets (content verified in load-bearing cases, offsets not).
- **Load-bearing assumption:** median-of-three is a reasonable consensus operator when one evaluator scored against a fabricated rubric — if you instead discard Kimi's D3/D4/D7 entirely (fruit of the invented anchors), consensus shifts to Claude/ChatGPT values (D3 9, D4 8–9, D7 8); no rollup moves by more than ~0.2.
- **Needs human verification:** David confirms the permissions cleanup intent before any settings.json edit (his own hard-limits rule); David decides whether v1.1 ships before or after the Scorecard goes on the CareerForge site.
