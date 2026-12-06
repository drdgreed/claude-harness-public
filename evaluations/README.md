# Independent evaluations

The **Harness Scorecard** is an evidence-anchored rubric for grading an AI coding-assistant
harness on eight dimensions (instructions, verification, skills, unattended loops, memory,
model routing, guardrails, observability). It was used to have three different vendors'
models grade the author's harness, and the disagreements between them were then
adjudicated against the repository.

**What was evaluated.** The subject is the author's *live* harness, the private repository
this one is curated from, as it stood on 8–9 August 2026. It is not this public export, which
leaves out personal skills and private loop wiring. Some findings were acted on the same
day. For example, the `dropdb` allow/ask contradiction that the 8 August runs flagged had
been removed by the 9 August run.

## Results

| Evaluation | Prompt | Evidence | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Code quality |
|---|---|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| [Claude Fable 5](evaluation-claude-fable5-run1-2026-08-08.md) | v1.0 | 33 live repo fetches | 9 | 9 | 9 | 9 | 8 | 8 | 8 | 9 | 8.75 |
| [ChatGPT](evaluation-chatgpt-run1-2026-08-08.md) | v1.0 | full repo ZIP | 9 | 10 | 9 | 8 | 8 | 6 | 8 | 8 | 8.75 |
| [Kimi K3](evaluation-kimi-k3-run1-2026-08-08.md) ⚠ | v1.0 | full repo ZIP | 8 | 9 | 7 | 7 | 8 | 8 | 7 | 9 | 8.5 |
| [Claude Fable 5, live machine](evaluation-claude-fable5-v1.1-live-2026-08-09.md) | v1.1 | live filesystem, fixtures run | 9 | 10 | 9 | 9 | 8 | 8 | 9 | 9 | 9.00 |

⚠ Kimi K3 scored against anchor text it invented. Its quoted anchors return zero matches
against the prompt. The [three-model synthesis](synthesis-three-model-2026-08-08.md) §3.5
documents this, and it is the reason v1.1 exists.

## What the exercise showed

- **Anchored bands held across vendors.** On v1.0, the three models' scores fell
  within one point of each other on 5 of 8 dimensions, with one unanimous, and no spread
  exceeded two points. Two of them independently arrived at a Code-quality rollup of
  exactly 8.75.
- **Most divergence came from the inputs, not from judgment.** One evaluator never opened
  the repository's self-audit document. Another misread `settings.json`. A third invented
  its rubric. Each became a v1.1 rule: a mandatory-reads manifest, a rule to quote every
  permissions list, and verbatim anchor IDs with an integrity check
  ([prompt v1.1](harness-scorecard-prompt-v1.1.md)).
- **The weakest scores stayed weakest.** Routing validation (D6) and a measured
  decline in recurrence (D5) are the two gaps every run named. The live run reports the
  correction share *worsening* (9% → 15%), which is the harness's own flag-for-revert
  criterion.

## Files

| File | What it is |
|---|---|
| [harness-scorecard-prompt-v1.0.md](harness-scorecard-prompt-v1.0.md) | The rubric used for the three 8 August runs |
| [harness-scorecard-prompt-v1.1.md](harness-scorecard-prompt-v1.1.md) | The revised rubric, with fixes derived from the calibration study |
| [reference-fetch-log-2026-08-08.md](reference-fetch-log-2026-08-08.md) | Proof that every reference URL in the prompt was fetched before use |
| `evaluation-*.md` | The four evaluations, as returned |
| [synthesis-claude-x-chatgpt-2026-08-08.md](synthesis-claude-x-chatgpt-2026-08-08.md) | Two-model adjudication; superseded by the three-model synthesis |
| [synthesis-three-model-2026-08-08.md](synthesis-three-model-2026-08-08.md) | Three-model adjudication, each ruling backed by a re-run check |

**Adjudicator disclosure.** The syntheses were written by Claude, the same model family as
one evaluator. Each ruling rests on a named re-run check, and two rulings go against the
Claude evaluator.

**Redactions.** The documents are otherwise verbatim. The changes: local paths shortened to
`~/`, private scheduled-job and runner names replaced with neutral descriptions, and one
personal skill removed from the evaluators' file lists.
