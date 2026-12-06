# Harness Scorecard — Cross-Model Synthesis

**Subject:** `drdgreed/claude-harness` (David Reed's Claude harness layer)
**Evaluators:** Claude Fable 5 (fresh-context subagent, Branch A via `gh` CLI, 33 fetches) × ChatGPT (Branch A via unpacked repo ZIP)
**Prompt:** Harness Scorecard v1.0 (identical for both runs)
**Synthesis date:** 2026-08-08 · Adjudication checks re-run against the repo during synthesis (see §3)

> **Adjudicator disclosure:** this synthesis was produced by Claude (same model family as one evaluator, and the assistant of the harness's author). Every adjudication below therefore rests on a named, re-run empirical check or on the scorecard's own anchor text — not on the adjudicator's preference. One adjudication (D4) goes *against* the Claude evaluator.

---

## 1. Evidence bases were not identical — read the deltas with that in mind

| | Claude Fable 5 | ChatGPT |
|---|---|---|
| Access | 33 files fetched live via `gh api`; several long files read partially (lessons.md to L-018, HARNESS_HANDBOOK to line 180) | Full repo ZIP unpacked; broader coverage |
| Saw that the other didn't | — | `tasks/HARNESS_ATTRIBUTE_MATRIX.md`, `tasks/AGENTIC_OS_PLAYBOOK.md`, `GETTING-STARTED.md`, lessons.md beyond L-018, ~7 more SKILL.md bodies, `qa_log.py`, preflight fixture contents |
| Neither saw | Live ledgers (`harness-metrics.jsonl`, `qa-ledger.jsonl`), launchd plists, the external nightly-runner code, unattended-run receipts, git history |

Both evaluators correctly declared these boundaries in their Evidence Appendices, and both capped scores where the missing artifacts mattered — the design's "score only what you can cite" rule held on both models.

## 2. Score comparison

| # | Dimension | Claude | ChatGPT | Δ | Synthesized likely score |
|---|-----------|:---:|:---:|:---:|:---:|
| D1 | Instruction Architecture | 9 | 9 | 0 | **9** |
| D2 | Verification & Evidence Discipline | 9 | 10 | 1 | **9–10** (see §3.4) |
| D3 | Skills & Workflow Automation | 9 | 9 | 0 | **9** |
| D4 | Loop Engineering & Unattended Operation | 9 | 8 | 1 | **8** (see §3.2) |
| D5 | Memory & Learning Loop | 8 | 8 | 0 | **8** |
| D6 | Model Routing & Cost Engineering | 8 | 6 | 2 | **7** (see §3.1) |
| D7 | Safety Guardrails & Permissions | 8 | 8 | 0 | **8** (same score, different facts — §3.3) |
| D8 | Observability & Evals | 9 | 8 | 1 | **9** (see §3.5) |

**Rollups:** Code quality — both models independently computed **8.75** (via different D2/D8 splits summing to the same total). Workflow speed: Claude 8.67 vs ChatGPT 7.67 → synthesized **~8.0**. Cost efficiency: Claude 8.67 vs ChatGPT 7.33 → synthesized **~8.0**.

Agreement summary: identical on 4 of 8 dimensions, within 1 point on 3, and 2 points apart on exactly one (D6). The scorecard's anchor bands did their job — the residual disagreements trace to three specific causes adjudicated below, not to general scoring drift.

## 3. Contradictions, adjudicated on evidence

### 3.1 D6 (Routing & Cost): Claude 8 vs ChatGPT 6 — the real disagreement. Likely: 7.

The two evaluators applied the same anchor to different readings of "in active use."

- **Claude's case for 7–8:** written tiering criteria + a structural cost lever "in active use," citing the SessionEnd hook that computes `cache_hit_rate` and a metric-driven routing decision. **Adjudication check — citation verified this session:** `tasks/CLAUDE_SETUP.md` line 236 reads *"Model default: reverting to Opus 4.8 per §3.1 after `/usage` check (owner action)"* — a real, retained record of a cost measurement changing a routing decision.
- **ChatGPT's case for 5–6:** "the submitted clone contains no retained cache-hit/cost-per-outcome dataset proving a structural cost lever is working at the expected economics." Also true: the ledger (`harness-metrics.jsonl`) lives outside the repo, so neither evaluator saw a single actual hit-rate number.

**Likely actual: 7.** The 7–8 anchor requires "at least one structural cost lever (caching verified by hit-rate, batch, budget caps) in active use." The *mechanism* is wired and one metric-driven decision is documented (verified above) — that is more than the 5–6 anchor's "one of these, not several." But "verified by hit-rate" is only demonstrable with the ledger, which was outside both evidence sets. Claude gave the architecture the benefit of the doubt; ChatGPT charged the evidence boundary against the score. Splitting on the verified facts: the lever exists and has fired at least once (7), but "in active use" as a *continuous practice* is unproven in the submitted evidence (not 8).

**Prompt defect exposed (v1.1 candidate):** the anchor phrase "in active use" carries no evidence criterion, so evaluators must choose between architecture-credit and receipts-only. Both choices were defensible; the prompt should pick one.

### 3.2 D4 (Loop Engineering): Claude 9 vs ChatGPT 8. Likely: 8.

Same anchor ("cited evidence the safety net works: a logged case of a gate stopping a bad run, dead-man alerts, or loop-health monitoring reviewed on a schedule"), opposite conclusions. Claude granted the 9–10 band on the dead-man predicate's documented hardening history; ChatGPT held at 8 because there is "strong evidence of the incident that motivated the safety net, but not a retained post-fix run log demonstrating a later dead-man/gate catch in operation."

**Adjudication — against the Claude evaluator.** ChatGPT's reading is the more faithful one: the incidents in the repo (the 12-day silent grader outage; the dated dead-man hardening) document the net *failing first and being fixed* — they prove the net was needed, not that it now works. Both evaluators agree the runner code and receipts live outside the repo. Evidence of a *post-fix catch* exists nowhere in either evidence set, so the 9–10 grant fails the scorecard's own "no 9–10 without cited feedback-loop evidence" rule. **Likely actual: 8.**

### 3.3 D7 (Safety): both scored 8 — but one of them misread the file. Claude's facts stand.

The scores agree; the *findings* contradict. Claude reported `dropdb` present in **both** `allow` and `ask`, plus blanket `rm:*`/`git:*`/`kill:*` allows. ChatGPT reported only that settings "require approval for `rm -rf`, force-push and `dropdb`" — no mention of the allow-list entries.

**Adjudication check — re-run against the repo this session:**

```
ALLOW :: ['Bash(git:*)', 'Bash(dropdb:*)', 'Bash(kill:*)', 'Bash(rm:*)']
ASK   :: ['Bash(rm -rf:*)', 'Bash(rm -fr:*)', 'Bash(git push --force:*)',
          'Bash(git push -f:*)', 'Bash(dropdb:*)']
dropdb in allow AND ask: True
```

**Claude's reading is correct; ChatGPT missed the allow entries.** This matters beyond bookkeeping: ChatGPT's D7 justification treats the ask-gate as covering `dropdb`, when its effective behavior depends on rule precedence between contradictory entries. The contradiction is the exact class of hole D7 exists to catch, and only one evaluator caught it. (ChatGPT's *other* D7 holdback — hooks lacking fixture coverage — is real and separately verified; see §3.5.)

### 3.4 D2 (Verification): Claude 9 vs ChatGPT 10 — same band, undefined distinction.

Both placed D2 in the 9–10 band on the same evidence (Stop-hook auditor grading raw tool output, layered subagent check, retained failure history). The scorecard's anchors define the *band* but say nothing about what separates a 9 from a 10 inside it, so this is taste, not disagreement. Worth noting: during the synthesis session itself, the claim-auditor hook **fired twice and blocked real unsupported claims** — live, current evidence the mechanism works, stronger than anything either evaluator could cite from the repo. **Likely actual: top of band.** *Prompt v1.1 candidate: define within-band criteria for 9 vs 10, or make the top band a single score.*

### 3.5 D8 (Observability): Claude 9 vs ChatGPT 8. Likely: 9 — but ChatGPT's holdback evidence is real and lands in the recommendations.

The 9–10 anchor is "cited evidence a measurement changed a decision — an edit rejected for regressing, a drift alert acted on." Claude met it verbatim with L-016 (an intuitive prompt "improvement" graded live, found regressive, reverted) and the persona A/B's honest no-result verdict. ChatGPT agreed the 7–8 anchor was met but held at 8 citing `HARNESS_ATTRIBUTE_MATRIX.md`: core hooks lack fixture matrices.

**Adjudication check — verified this session:** the matrix does say exactly that (*"the harness's own quality mechanisms… have fixture matrices in only one case"*, with the claim-auditor's three waved-through fabricated claims named as the motivating incident). The evidence is real — but it is a **reliability gap in the measuring instruments**, which the anchors assign to no dimension explicitly; the D8 anchor as written is satisfied by L-016. **Likely actual: 9 on the rubric as written**, with the fixture gap promoted to the #2 recommendation below rather than silently discounted. (Note: Claude never fetched the attribute matrix at all — the partial-read budget cost it the repo's single most self-critical document.)

## 4. Synthesized recommendations, prioritized

The two top-3 lists overlap on two of three items. Merged and ordered by (verified severity × effort):

1. **Fix the permission surface — hours of work, and the only non-probabilistic wall.** *(Claude's #1; missed by ChatGPT; contradiction empirically re-verified this session — §3.3.)* Remove `Bash(dropdb:*)` from `allow` (it's already in `ask`); narrow `Bash(rm:*)`, `Bash(kill:*)`, `Bash(git:*)`; give unattended runs a mechanically narrower profile (`--allowedTools`) instead of prose limits [R9][R10]. First because permission rules are enforced regardless of what the model decides, and a contradictory rule's behavior is precedence-dependent — undefined is the wrong property for the last line of defense.

2. **Give every critical hook the fixture matrix the repo already prescribes for itself.** *(ChatGPT's #1, citing the repo's own audit — verified this session: `HARNESS_ATTRIBUTE_MATRIX.md` §3.4, recommendation "N10".)* `claim-auditor`, `pre-bash-guard`, `session-preflight` get seeded PASS/FAIL/BLOCK cases mirroring `graph-orchestration/fixtures/`, wired into `harness-doctor`. The auditor once waved through three fabricated claims from a parsing bug; a fixture matrix is what makes that class of regression impossible to ship twice. Strengthens D2, D7, and D8 simultaneously — the highest-leverage single build in either report.

3. **Turn the learning loop's promise into a number.** *(Both evaluators' finding, near-verbatim agreement — the strongest convergent signal in the synthesis.)* qa-capture already defines the health criterion (correction rate trending down) and lessons.md's RECURRENCE blocks prove rules alone don't stop repeats. Build the readout both models specified: rule-level efficacy over `qa-ledger.jsonl` (rule → pre/post recurrence → last firing → keep/generalize/promote-to-hook/delete). D5 moves from "excellent architecture" to "demonstrated loop" [R6].

4. **Close the D6 dispute with data you already collect.** *(Both evaluators; also resolves this synthesis's one 2-point divergence.)* Two parts: (a) a weekly routing report from `harness-metrics.jsonl` — model mix, cache-hit rate, cost per accepted outcome, cheap-path escalation rate; (b) one `ab-run` sweep, Sonnet vs Opus arms on the existing case corpus. Whichever evaluator's D6 instinct was right, this makes the next evaluation's answer empirical [R1][R2][R8].

5. **Shrink the evidence boundary that cost you points in both runs.** Mirror (or snapshot) into the repo: the nightly-runner script, launchd plists, and periodic redacted ledger excerpts. Both evaluators explicitly capped D4/D6/D8 at the evidence boundary; ~an hour of syncing makes the harness's strongest claims *auditable* instead of asserted — which is the harness's own house standard.

## 5. What the cross-model experiment says about the Scorecard itself (CareerForge findings)

The build's load-bearing assumption — *anchored bands constrain cross-model variance enough that scores are comparable* — is **substantially confirmed**: 4/8 identical, 7/8 within one point, and both models independently derived the identical Code-quality rollup (8.75). The three residual divergence causes are all fixable in the instrument:

1. **Evidence-set asymmetry** (ZIP vs partial fetches) explained more divergence than model judgment did — D8's 1-point gap came entirely from a file one evaluator never opened. *v1.1 fix:* make the intake specify a canonical file manifest for repo submissions, and require evaluators to fetch named self-audit documents if present.
2. **One factual misread** (ChatGPT on settings.json) survived to the final output because nothing in the protocol forces re-verification of parsed config. *v1.1 fix:* add a self-audit line — "for any settings/permissions finding, quote the exact entries from every list they appear in."
3. **Anchor ambiguities** — "in active use" (D6) and the undefined 9-vs-10 distinction (D2) — produced defensible-but-divergent scores. *v1.1 fix:* attach an evidence criterion to "active use"; define the top band's internal boundary.

A third-model run (Gemini) on the same paste bundle would test whether these fixes are needed before publication or merely nice-to-have.

---

## Checkpoint

- **Weakest points:** (1) the synthesized "likely" scores in §2 are the adjudicator's judgment over two samples — a third evaluator could shift D4/D6/D8 by a point; (2) the adjudicator shares a model family with one evaluator (disclosed above; mitigated by re-run checks and one against-family ruling, not eliminated); (3) §5's instrument findings generalize from n=2 models and n=1 harness — a sparse-harness submission might show different variance behavior.
- **Unverified:** ChatGPT's line-number citations (its cited *content* was verified in three load-bearing cases — §3.1, §3.3, §3.5 — but its `lines N–M` offsets were not independently checked); the claim that Claude's 33-fetch budget was the *cause* of missing the attribute matrix (plausible, not proven).
- **Load-bearing assumption:** the three §3 adjudications rest on the premise that the anchor text as written is the arbiter — if David intends the anchors aspirationally rather than literally, D4 and D8 both move.
- **Needs human verification:** David confirms the settings.json cleanup (rec #1) matches his intent before anyone edits a permissions file — per his own hard limits, that surface is never edited unattended.
