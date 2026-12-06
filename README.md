# claude-harness

**A production operating layer for Claude Code — governance-first, evidence-driven, and grounded in primary sources.**

This is the curated harness that runs Claude Code across a working engineer's machines: a lean always-on constitution, a permission model, a zero-cost session-start gate, and a set of purpose-built skills for real day-to-day software work. It is designed around one thesis — **an AI coding agent is only as good as the guardrails and context discipline you wrap around it** — and it is opinionated about not shipping regressions, not self-certifying "done," and not editing production surfaces unattended.

It is deliberately *not* an autonomous self-modifying agent. Every consequential change stays human-gated. The intelligence here is in the **discipline**, not the spectacle.

> **New to Claude Code?** Read **[GETTING-STARTED.md](GETTING-STARTED.md)** first — a step-by-step walkthrough that assumes no prior experience, installs one skill in 60 seconds, and tiers all 16 skills by how much adapting they need. This README is the map; that file is the road.

---

## The core idea: four layers, priced by what they cost you

Every piece of the harness lives at exactly one layer, and the placement rule is **content lives at the cheapest layer that still gets it applied.** Layer 0 is paid on *every* model call and is multiplied by every subagent you spawn — so it stays ruthlessly lean; everything else is paid only when it's actually needed.

```mermaid
flowchart TB
    HOOK["SessionStart hook · session-preflight.sh<br/><i>exception-based — injects context ONLY on a tripped check</i>"]

    subgraph L0["Layer 0 · Always-on — paid every turn, inherited by every subagent"]
        direction LR
        CM["CLAUDE.md<br/>persona · hard limits<br/>evidence ledger"]
        ST["settings.json<br/>allow / deny / ask<br/>autoMode · plugins"]
        MEM["memory index<br/>(MEMORY.md)"]
    end

    subgraph L1["Layer 1 · Auto-triggered — paid only on trigger-phrase match"]
        SK["skills/ — purpose-built skills"]
    end

    subgraph L2["Layer 2 · On-demand — ~free until opened"]
        TASKS["tasks/ — playbooks · lessons · the Engineer's Handbook"]
    end

    subgraph L3["Layer 3 · Unattended — governed by an explicit loop policy"]
        LOOPS["nightly loops · cloud routines"]
    end

    HOOK --> L0
    L0 --> L1 --> L2
    L0 -. governs .-> L3
```

The placement test for anything competing for Layer 0: *"Would removing this line cause Claude to make a mistake?"* If not, it gets cut or pushed down a layer. A bloated always-on layer doesn't make the agent smarter — it makes it ignore the instructions that matter.

> The full rationale, file-by-file, with every practice tied to a primary Anthropic source, lives in **[`tasks/HARNESS_HANDBOOK.md`](tasks/HARNESS_HANDBOOK.md)** — written so another engineer can institute the same system without inheriting the archaeology.

---

## What's inside

| Path | Layer | What it is |
|---|---|---|
| `CLAUDE.md` | 0 | The constitution: staff-engineer persona, **hard limits** for unattended work, KISS/YAGNI/DRY principles, verify-empirically doctrine, the **Evidence Ledger** every completion claim must satisfy. |
| `settings.json` | 0 | Permission model — explicit `allow` / `deny` / `ask` lists, secret-path denials, `autoMode` trust boundaries, and the enabled plugin set. |
| `hooks/` | — | Four deterministic gates covering the session lifecycle (table below). Every one exists because the equivalent prose rule had already failed at least once. |
| `skills/` | 1 | Purpose-built skills — `ls skills/` for the current set. *(A count here would be a number that drifts; this harness's own rule is that counts are pointers.)* |
| `tasks/` | 2 | Operating reference, loop-engineering playbooks, and the Engineer's Handbook. |
| `bin/harness-doctor` | — | Deterministic self-check for the harness itself — sync state, manifest coverage, hook registration/executability, skill frontmatter parsing, Layer-0 line budget, observability presence. Exits nonzero on failure. |

### The hooks — where "always do X" stops being a sentence

*"If Claude already does something correctly without the instruction, delete it or convert it to a hook — hooks are deterministic and guarantee the action happens."* These four are the rules that had to become code.

| Hook | Event | What it guarantees |
|---|---|---|
| `session-preflight.sh` | `SessionStart` | Five checks, **exception-based** — silent (≈zero tokens) when clean: memory anti-poisoning scan · git pre-flight (local `main` behind origin; branch tracking a deleted remote — the "work on a frozen, already-merged branch" trap) · opt-in per-repo health smoke · **always-on lessons digest** so "read your lessons at session start" is enforced by code, not hope · memory-store integrity. |
| `pre-bash-guard.sh` | `PreToolUse:Bash` | **Denies** destructive git (`reset --hard`, `checkout -- <path>`, `clean -f`, `stash pop/drop`) when it would eat uncommitted work — normalizing `git -C <path>` first, because the substring form silently missed it. **Warns** when a backgrounded job is piped into a buffering filter, which destroys the only signal distinguishing "slow" from "stalled". |
| `claim-auditor.sh` | `Stop` | Greps the final message for completion claims; if it finds one, a **fresh-context grader on a cheaper model** audits it against raw tool output — *artifacts, never the assistant's own narration* — and blocks unless each claim cites evidence. Absence of evidence is a finding, not a pass. Fires only when a claim exists, so it is free otherwise. |
| `session-metrics.sh` | `SessionEnd` | Appends one JSON record per session (tokens by model, **cache hit rate**, tool calls, tool errors, refusals by category) to a local JSONL ledger. The zero-infrastructure floor under OpenTelemetry: it makes "verify your prompt cache actually hits" and "watch cost per outcome" checkable with `jq` and no collector. |

All four **fail open** by design: a missing dependency, unparseable input, or timeout exits cleanly. A guard that wedges a session is worse than no guard.

### The skills

| Skill | What it does |
|---|---|
| `model-triage` | Classifies a task before you start it and outputs the exact session config — top-tier model, default, or cheap delegation. |
| `loop-engineering` | Designs, runs, and audits unattended loops (nightly verifiers, `/loop`, scheduled routines) safely. |
| `automation-discovery` | Builds an evidence corpus from your real work traces, audits it, and presents a grounded **offer sheet** of automations — then builds only the one you pick and proves it with receipts. |
| `blindspot-pass` | Adversarial sweep for unknown-unknowns before high-stakes or unfamiliar work; returns a ranked, file-cited risk table. |
| `clean-my-ai-harness` | Maps the setup the model can actually see and prepares a *safe*, review-gated cleanup plan after model or config drift. |
| `memory-audit` | Periodically re-verifies and curates the file-based memory store against current reality. |
| `merge-quiz` | Inverted code review for high-stakes merges — generates a report that ends in a quiz you must pass before the change lands. |
| `graph-orchestration` | Makes every spec declare **how the work decomposes** — pattern, node table, output contracts, effort tiering — plus a deterministic preflight script that gates unattended execution. Ships with a fixture matrix (see below). |
| `qa-capture` | Logs QA signals each session and surfaces matured lessons as **proposed** rule edits — never self-applied. |
| `session-handoff` | Produces a structured end-of-session summary before context is cleared. |

Two skills in the live harness are deliberately **not** exported here — `morning-checks` (hard-wired to private loop paths and job names) and `role-targeted-resume` (personal). Earlier revisions of this README listed them anyway; that was the exact "counts and lists drift out of sync with reality" failure this harness warns about, now corrected.

### Proving a gate can actually fail

`skills/graph-orchestration/fixtures/` is the pattern worth copying: a table of **case → expected verdict → expected exit code**, with cases designed to fail, not only to pass. A verifier that has never been shown failing is decoration. The same discipline is applied to `bin/harness-doctor`, which was validated against a seeded truncated-frontmatter file and a seeded non-executable hook — *and* against a healthy control, to prove it doesn't fire spuriously.

### Graded by three vendors' models

[`evaluations/`](evaluations/) holds the **Harness Scorecard**, an evidence-anchored rubric with eight dimensions. It also holds four evaluations of the live harness this repository is curated from, by Claude, ChatGPT and Kimi, and the adjudications of where they disagreed. One evaluator invented its own rubric text and scored against it. That failure became the scorecard's v1.1 integrity rule.

---

## The operating philosophy

A few load-bearing rules from `CLAUDE.md`, because they're the reason this harness exists:

- **Verify empirically — never assume.** Read files before claiming their contents; run code before declaring it works; treat "done / merged / deployed" as a *claim* to be checked, not a fact.
- **Hard limits on unattended work.** Unattended commits cap at ~200 changed lines. Auth, billing, migrations, and prod deploy files are never edited unattended. An unknown secret or convention is a full stop, not a guess.
- **Evidence Ledger.** Every "done / passing / working" claim states what was implemented, the command that ran and its output, the scenarios tested, what was *not* tested, and the external gate still standing between it and production. Words like *verified*, *complete*, and *proven* are banned unless the ledger backs them field-by-field.
- **Propose, don't self-edit.** Governing files change only with human approval. The self-improvement loop drafts rule edits with a rationale and an exact diff; a human accepts them.

---

## How it's kept in sync

The live copy runs from a one-way **publisher → consumer** sync: one machine is the source of truth, and a small manifest-driven script mirrors a curated set of files — `CLAUDE.md`, `settings.json`, `hooks/`, `skills/`, `tasks/` — into `~/.claude` (and `~/`) on every machine. Each machine stays byte-identical without hand-copying, and the source-of-truth machine is the only writer. *(The machine-specific sync script and manifest are not included here — they encode private repo and host names. What **is** included is `bin/harness-doctor`, the check that runs after every sync: it verifies hooks are registered *and executable*, skill frontmatter actually **parses** (a YAML `#` once truncated a skill's entire trigger list while the skill still appeared in the listing), and the Layer-0 line budget is intact. It runs standalone — no sync layer required.)*

---

## Why it's here

Most Claude Code harnesses are either three-line CLAUDE.md files or unshared private lore. This one is neither — it's a complete, documented, primary-source-grounded system, published so other engineers can see how a disciplined production harness is actually assembled. Start with the **[Engineer's Handbook](tasks/HARNESS_HANDBOOK.md)**.

## License

This work is published for viewing and evaluation only. It is **not** open source. All rights are reserved — no permission is granted to use, copy, modify, distribute, or create derivative works from any part of it without prior written permission. See [`LICENSE`](LICENSE).

---

*Built for [Claude Code](https://code.claude.com). © 2026 David Reed. All rights reserved.*
