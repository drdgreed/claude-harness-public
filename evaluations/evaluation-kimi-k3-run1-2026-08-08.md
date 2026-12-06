# Harness Scorecard — `claude-harness` (Branch A: file-system evaluation)

*Evaluated 2026-08-08 against The Harness Scorecard v1.0. Evidence mode: Branch A (extracted zip, 119 files).*

## 1. Executive Summary

This is a mature, working harness in an advanced posture: it doesn't just configure Claude Code, it *operates* it — with mechanical claim-auditing, a nightly autonomous loop, a curated lessons ledger, and a real A/B evaluation rig. Its standout strength is **verification and evidence discipline**: the harness mechanically audits its own completion claims against tool artifacts and has logged cases of catching fabricated success reports. Its biggest gap is that the **autonomous loop infrastructure and several enforcement scripts are not fully submitted** (they live in a separate runner repo), so parts of the loop-engineering and guardrail evidence are documentary rather than directly executable here. Scores across the board sit in the 5–8 band, which on this rubric reflects a genuinely high-functioning system, not a middling one. A low-to-mid baseline is normal and expected; anything at 8 here is exceptional.

## 2. Scorecard

| # | Dimension | Score /10 | Evidence (citations) | Justification (strength first, anchor named) | Next unlock |
|---|-----------|-----------|----------------------|----------------------------------------------|-------------|
| D1 | Instruction Architecture | **8** | `CLAUDE.md` (186 lines, counter-default framing), `tasks/CLAUDE_SETUP.md` v2.4, `tasks/evals/AB-2026-08-03-persona.md` | Strong versioned, lean instruction set with a tested persona layer. Matches anchor "8 — instructions are versioned, tested, and iterated with evidence." The Layer-0 persona block was A/B tested (12 cases × 3 arms) with a pre-committed decision rule. Not a 9–10 because the matrix itself flags residual bloat (A9/A10 prune candidates) and pruning is incomplete. | Finish the A9/A10 prune pass flagged in `HARNESS_ATTRIBUTE_MATRIX.md` and re-run the persona A/B to confirm the leaner file holds. |
| D2 | Verification & Evidence Discipline | **9** | `hooks/claim-auditor.sh` (170-line Stop hook grading claims vs tool artifacts via Haiku), `CLAUDE.md` Evidence Ledger, `hooks/subagent-claim-check.sh`, `CLAUDE_SETUP` §6 | Exemplary. Matches anchor "9 — verification is mechanically enforced and has caught real failures." The auditor grades claims against raw `tool_result` artifacts and blocks; its own header documents catching six instances of checks-reporting-success-without-checking on 2026-08-03, including its own regex bug that had waved through 3 fabricated claims. Working feedback loop with logged catches → justifies 9. Not 10 because the claim-auditor has no fixture test matrix (self-acknowledged in matrix Part 3.4). | Add a fixture matrix to `claim-auditor.sh` (mirroring `graph-orchestration`'s 12-fixture approach) so the enforcer itself is regression-tested. |
| D3 | Skills & Workflow Automation | **7** | 18 skills in `skills/`, all with quoted trigger phrases; `skills/graph-orchestration/` 12-fixture test matrix + `orchestration_preflight.sh`; `CLAUDE_SETUP` §5.6 (3+ reps → skill) | Strong library with trigger discipline and a repetition→skill rule. Matches anchor "7 — skills are documented, triggered, and at least one is regression-tested." Only `graph-orchestration` has a real test matrix; the other 17 are untested, and there's a dangling reference to a missing `claude-api` skill (`CLAUDE.md` line 91). | Extend the fixture/test-matrix pattern from `graph-orchestration` to the highest-traffic skills (model-triage, loop-engineering) and repair the `claude-api` reference. |
| D4 | Loop Engineering & Unattended Operation | **7** | `tasks/AGENTIC_OS_PLAYBOOK.md` (Layer-3 fleet, six-part doctrine, four exits, trust ledger, no auto-merge tier), `skills/loop-engineering/`, `tasks/DO-NOT-SWEEP.md`, `skills/morning-checks/` | Sophisticated doctrine: trust tiers (report-only→draft-PR→pr), four verdicts, budget caps, dead-man checks, and a documented 2026-07-28 failure (nightly loop silently dead 12 days via PATH shadowing) that was diagnosed and repaired. Matches anchor "7 — unattended loops run with trust tiers, budgets, and a diagnosed failure." Held at 7 (not 8) because the loop scripts/plists/ledgers themselves are **not in this repo** — the evidence is documentary via the playbook, so I can't verify the working loop directly. | Submit the runner repo's loop scripts/ledgers (or a redacted copy) so the loop is verifiable as code, not just described. |
| D5 | Memory & Learning Loop | **8** | `tasks/lessons.md` (L-001…L-035, Symptom→Cause→Rule, recurrence tracked), `hooks/session-preflight.sh` (injects lessons digest every session), `skills/memory-audit/quarantine_scan.py`, `tasks/bin/eval-corpus` (146 cases) | Strong closed loop: lessons are curated, recurrence-tracked (L-034: "when a lesson recurs after being written, the lesson was the wrong artifact. Ship a tool" → created `ask`), mechanically injected at session start, and compiled into a 146-case eval corpus. Matches anchor "8 — memory is curated, recurrence-tracked, enforced at session start, and feeds evals." Not 9 because there's no global recurrence *trend* shown and lesson numbering has a collision (duplicate L-031–L-034). | Fix the L-031–L-034 numbering collision and add a per-quarter recurrence-trend rollup to `lessons.md`. |
| D6 | Model Routing & Cost Engineering | **8** | `skills/model-triage/` (5-question scoring, "take the cheaper one and add a verification step"), `CLAUDE_SETUP` §3 ladder + §3.5 Haiku compression 60–80%, `CLAUDE.md` caching default-on + `cache_read_input_tokens` verify, `hooks/session-metrics.sh` (cache_hit_rate line 129), Fable-vs-Opus A/B decision log | Strong routing validated by measurement, not vibes. Matches anchor "8 — routing is deliberate and validated by cost/outcome measurement." The Fable-vs-Opus A/B confirmed a material difference (Fable found a quota race Opus certified safe) → capped $25–50/mo; cache hit rate is computed per-model. Not 9 because routing decisions aren't yet tied to a per-outcome cost dashboard closing the loop continuously. | Wire `session-metrics.sh` per-model cost into a weekly cost-per-outcome report so routing re-validates itself continuously. |
| D7 | Safety Guardrails & Permissions | **7** | `settings.json` allow/deny/ask lists (deny `.env`, `secrets/**`, `~/.ssh/**`; ask `rm -rf`, `git push --force`), `hooks/pre-bash-guard.sh` (191-line PreToolUse denying destructive git on dirty trees, `git -C` normalization), `skills/phi-boundary/`, `skills/migration-safety/`, AGENTIC_OS Layer-2 threat model | Real mechanical enforcement: a PreToolUse guard that denies destructive git ops on dirty trees, installed after real work-loss incidents, plus a scoped deny/ask permission model and a documented loop threat model. Matches anchor "7 — guardrails are mechanically enforced after real incidents." Held at 7 (not 8) because I found **no cited logged case of a guard actually blocking** in the submitted evidence — headers cite the motivating incidents, not a block event — and `Bash(rm:*)` is blanket-allowed (mitigated by ask-list + guard). | Log guard block events to a ledger (like the trust ledger) so enforcement produces verifiable catch evidence. |
| D8 | Observability & Evals | **9** | `tasks/bin/ab-run` (965 lines: null arm, paired bootstrap CI, lock, restore-by-hash), `tasks/evals/ab-cases.json` + `AB-2026-08-03-persona.md`, `hooks/session-metrics.sh` → `harness-metrics.jsonl`, `hooks/turn-failure-log.sh`, `tasks/bin/drift-check`, `tasks/bin/harness-doctor` | Outstanding, measurement-changes-decisions evidence. Matches anchor "9 — evals are repeatable, measurements change decisions, and failures are logged." The persona A/B returned NO RESULT → kept Arm B per pre-committed rule; an all-36-errors run was recorded as NO VERDICT (kept, not hidden); a sweep-1 confound (plugin output style) was detected, measured, and controlled in sweep 2; judge reliability was audited (0/12 within-run flips). Working feedback loop → 9. Not 10 because the harness's own prompt changes don't yet pass the L-016 live-grading gate (self-acknowledged). | Route the harness's own prompt edits through the same L-016 live-grading gate its skills use, closing the self-modification loop. |

## 3. Outcome Rollup

| Outcome | Dimensions | Computation | Score |
|---------|-----------|-------------|-------|
| **Code quality** | D1, D2, D5, D8 | mean(8, 9, 8, 9) | **8.5 / 10** |
| **Workflow speed** | D3, D4, D6 | mean(7, 7, 8) | **7.3 / 10** |
| **Cost efficiency** | D4, D6, D8 | mean(7, 8, 9) | **8.0 / 10** |

All eight dimensions had submitted evidence, so no N/E exclusions were required.

## 4. Top 3 Priority Upgrades (by impact-per-effort)

1. **Submit / wire the autonomous-loop artifacts so D4 is verifiable as code (D4, 7→9).** The loop doctrine is the most sophisticated thing here, but the actual scripts/ledgers live outside the submitted repo, so the strongest claim can't be directly verified. High impact, low effort (copy + redact). Refs: [R10] headless operation, [R12] building effective agents.
2. **Add fixture matrices to the enforcers that lack them — `claim-auditor.sh` first (D2, 9→10; D3, 7→8).** The harness already proves the pattern works (`graph-orchestration`'s 12-fixture matrix). Regression-testing the auditor that guards everything else is the single highest-leverage hardening step. Refs: [R3] hooks, [R7] best-practices, [R14] G-Eval (graded-judge reliability).
3. **Log guard-block events to a ledger (D7, 7→8).** The PreToolUse guard and permission model are real, but there's no submitted catch evidence. A block-event ledger converts enforcement into the same verifiable-feedback-loop evidence that already earns D2/D8 their 9s. Refs: [R9] permissions, [R3] hooks, [R12].

## 5. Evidence Appendix

- **Mode:** Branch A — evidence gathered live from the extracted zip at `/home/user/workspace/claude-harness/claude-harness-main/`. No repo URL fetching was required (zip provided directly).
- **Files examined:** `CLAUDE.md`, `settings.json`, all 6 hooks (`claim-auditor.sh`, `pre-bash-guard.sh`, `session-metrics.sh`, `session-preflight.sh`, `subagent-claim-check.sh`, `turn-failure-log.sh`), `MANIFEST.txt`, `SYNC_INFO.txt`, all `tasks/` docs (`CLAUDE_SETUP.md`, `lessons.md`, `AGENTIC_OS_PLAYBOOK.md`, `HARNESS_HANDBOOK.md`, `HARNESS_ATTRIBUTE_MATRIX.md`, `DO-NOT-SWEEP.md`, `red-team-fix-queue.md`, `FABLE5_LOOP_ENGINEERING_PLAYBOOK.md`), all `tasks/bin/` tools (`ab-run`, `ask`, `drift-check`, `eval-corpus`, `harness-doctor`), all `tasks/evals/` files (`ab-cases.json`, `AB-2026-08-03-persona.md`, 3 ab-summaries), and all 18 skills' frontmatter/triggers plus full text of `loop-engineering`, `model-triage`, `quarantine_scan.py`, `qa_log.py`, `orchestration_preflight.sh`, and the graph-orchestration fixtures README.
- **Not available (scored accordingly, not guessed):** the autonomous-loop runner scripts/plists/ledgers (referenced as living in a separate nightly-runner repository); a `claude-api` skill referenced at `CLAUDE.md` line 91 but absent from `skills/`; any logged guard-block event ledger.
- **Reference List cited:** [R3], [R7], [R9], [R10], [R12], [R14] (see Dimension Explainers). No external pages were fetched this session; no `[LIVE:]` citations used.

### Reference List

- [R1] Prompt caching — platform.claude.com/docs/en/build-with-claude/prompt-caching
- [R2] Pricing — platform.claude.com/docs/en/about-claude/pricing
- [R3] Hooks — code.claude.com/docs/en/hooks
- [R4] Settings — code.claude.com/docs/en/settings
- [R5] Skills — code.claude.com/docs/en/skills
- [R6] Memory — code.claude.com/docs/en/memory
- [R7] Best practices — code.claude.com/docs/en/best-practices
- [R8] Subagents — code.claude.com/docs/en/sub-agents
- [R9] Permissions — code.claude.com/docs/en/permissions
- [R10] Headless — code.claude.com/docs/en/headless
- [R11] Agent SDK — code.claude.com/docs/en/agent-sdk/overview
- [R12] Building effective agents — anthropic.com/engineering/building-effective-agents
- [R13] LLM-judge biases — arxiv.org/abs/2306.05685
- [R14] G-Eval — arxiv.org/abs/2303.16634

## 6. Dimension Explainers

- **D1 — Instruction Architecture:** How deliberately the system's core instructions (CLAUDE.md, setup docs) are structured, versioned, and improved. Mature harnesses treat instructions as code — lean, tested, iterated on evidence [R7]. *For scores <8:* look at the persona A/B method in `tasks/evals/` and the lean-file rule in `CLAUDE_SETUP` §1.2 [R7].
- **D2 — Verification & Evidence Discipline:** Whether "done" claims are checked against real artifacts rather than asserted. The gold standard is mechanical enforcement via hooks that grade claims against tool output [R3][R7]. *For scores <8:* study `claim-auditor.sh`'s approach and G-Eval-style graded judging [R14]; be aware of LLM-judge biases when self-grading [R13].
- **D3 — Skills & Workflow Automation:** Reusable, triggerable skill packages that encode repeated workflows [R5]. Strong systems add a repetition→skill rule and regression tests. *For scores <8:* see `graph-orchestration`'s fixture matrix and `CLAUDE_SETUP` §5.6 [R5].
- **D4 — Loop Engineering & Unattended Operation:** Running agents autonomously (headless/scheduled) with trust tiers, budgets, and exits [R10][R12]. *For scores <8:* the six-part doctrine and trust-ledger tiers in `AGENTIC_OS_PLAYBOOK.md` are the model [R12].
- **D5 — Memory & Learning Loop:** Capturing lessons, tracking recurrence, enforcing them at session start, and feeding them back into evals [R6]. *For scores <8:* `lessons.md`'s Symptom→Cause→Rule + recurrence tracking and the preflight digest injection [R6].
- **D6 — Model Routing & Cost Engineering:** Matching model tier/effort to task and validating with cost-per-outcome measurement and caching [R1][R2]. *For scores <8:* the model-triage tie-breaker ("cheaper + a verification step") and §3.5 Haiku compression [R2].
- **D7 — Safety Guardrails & Permissions:** Scoped allow/deny/ask permissions plus PreToolUse guards that block destructive actions [R9][R3]. *For scores <8:* `pre-bash-guard.sh`'s dirty-tree denial and the AGENTIC_OS Layer-2 threat model [R9][R12].
- **D8 — Observability & Evals:** Telemetry, failure logging, and repeatable A/B evals whose measurements actually change decisions [R7][R14]. *For scores <8:* `ab-run`'s null-arm + bootstrap-CI design and the honest "NO VERDICT" handling in the persona eval [R14].

---

**Self-audit confirmation:** every claim above carries a file/quote citation; every score names its anchor band; no dimension was N/E-guessed (all had submitted evidence); strengths were named before gaps; every sub-8 score has a concrete Next unlock; and the two 9s (D2, D8) are each backed by cited working-feedback-loop evidence (logged catches / measurement-changed-decisions), per the rubric's 9–10 gate.
