---
name: blindspot-pass
description: Adversarial sweep for unknown unknowns before high-stakes or unfamiliar work — scan the actual territory (code, docs, adjacent systems) for landmines the request didn't mention, and deliver a ranked, file-cited risk table. Use when the user says "blindspot pass", "what am I missing", "sweep for landmines", or when starting work in an unfamiliar codebase/domain outside a brainstorming conversation. If superpowers:brainstorming is already running, do NOT trigger separately — run the pass as a stage inside it.
---

# Blindspot Pass — find the unknowns before they cost three PRs

The prompt is a map; the codebase is the territory. This pass hunts the gap: things the
request didn't mention that will bite mid-implementation.

## Procedure

1. **Establish who's asking and what they know.** One line back to the user: "Here's what I
   understand you know and intend — correct me." His answer calibrates question quality.
2. **Scan the territory, not your priors.** Read the actual files, configs, migrations,
   docs, and adjacent modules the task will touch. Check the standing sources: this repo's
   `docs/AGENT_LESSONS.md`, `~/tasks/lessons.md`, memory files.
3. **Name risk categories out loud** while sweeping: legacy integrations · migration order ·
   rate limits · race conditions · permission/auth models · breaking API changes ·
   dependency and environment assumptions · second-order effects on other consumers.
4. **Deliver the risk table** — ranked by (likelihood × cost), each row:
   - what it is (one line)
   - why it matters here (one line)
   - recommended handling
   - citation: the actual file(s)/line(s) read. Inference is labeled "inference".
   - response column the user fills: (a) accept handling · (b) different handling · (c) N/A

## Rules

- Claims about the territory cite real files actually read. A fabricated specific destroys
  the pass's authority. If the user didn't read it, say so.
- 3–7 risks, ranked. A 20-row table is a scan log, not a blindspot pass.
- This is a READ + REPORT move: no edits, no fixes, no implementation. The deliverable is
  the table; what to do about it is the user's call (or the next stage's job).
