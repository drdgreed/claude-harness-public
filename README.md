# claude-harness

**A production operating layer for Claude Code — governance-first, evidence-driven, and grounded in primary sources.**

This is the curated harness that runs Claude Code across a working engineer's machines: a lean always-on constitution, a permission model, a zero-cost session-start gate, and a set of purpose-built skills for real day-to-day software work. It is designed around one thesis — **an AI coding agent is only as good as the guardrails and context discipline you wrap around it** — and it is opinionated about not shipping regressions, not self-certifying "done," and not editing production surfaces unattended.

It is deliberately *not* an autonomous self-modifying agent. Every consequential change stays human-gated. The intelligence here is in the **discipline**, not the spectacle.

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
        SK["skills/ — 11 purpose-built skills"]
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
| `hooks/session-preflight.sh` | — | The session-start gate. **Exception-based by design:** silent (zero tokens) when everything's clean; emits context only when a check trips. |
| `skills/` | 1 | Eleven purpose-built skills (table below). |
| `tasks/` | 2 | Operating reference, the cross-session lessons ledger, loop-engineering playbooks, and the Engineer's Handbook. |
| `bin/` | — | The one-way sync tooling (`harness-sync` + a double-clickable `.command`). |

### The session-start preflight gate

A single hook enforces five best-practices checks so they're *deterministic* rather than left to the model remembering to do them — and it costs nothing when there's nothing to say:

1. **Memory anti-poisoning scan** — flags HIGH/MEDIUM-risk content in the memory store before it's ever treated as instructions.
2. **Git pre-flight** — warns when local `main` is behind origin, or when the current branch is tracking a deleted remote (the classic "work on a frozen, already-merged branch" trap).
3. **Project health smoke** — runs an opt-in, time-bounded health check per repo; silent when green.
4. **Lessons digest** — injects the cross-session lessons index so the "read your lessons at session start" mandate is enforced by code, not hope.
5. **Memory-store integrity** — notices when a project's memory store is missing its index.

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
| `morning-checks` | One-shot read of last night's loops, the overnight suite, PR status, and system health. |
| `qa-capture` | Logs QA signals each session and surfaces matured lessons as **proposed** rule edits — never self-applied. |
| `role-targeted-resume` | Triages a job posting, researches the company, runs level-fit analysis, and produces a clean ATS-friendly résumé. |
| `session-handoff` | Produces a structured end-of-session summary before context is cleared. |

---

## The operating philosophy

A few load-bearing rules from `CLAUDE.md`, because they're the reason this harness exists:

- **Verify empirically — never assume.** Read files before claiming their contents; run code before declaring it works; treat "done / merged / deployed" as a *claim* to be checked, not a fact.
- **Hard limits on unattended work.** Unattended commits cap at ~200 changed lines. Auth, billing, migrations, and prod deploy files are never edited unattended. An unknown secret or convention is a full stop, not a guess.
- **Evidence Ledger.** Every "done / passing / working" claim states what was implemented, the command that ran and its output, the scenarios tested, what was *not* tested, and the external gate still standing between it and production. Words like *verified*, *complete*, and *proven* are banned unless the ledger backs them field-by-field.
- **Propose, don't self-edit.** Governing files change only with human approval. The self-improvement loop drafts rule edits with a rationale and an exact diff; a human accepts them.

---

## How it's kept in sync

The live copy runs from a one-way **publisher → consumer** sync: one machine is the source of truth, and a small manifest-driven script mirrors a curated set of files — `CLAUDE.md`, `settings.json`, `hooks/`, `skills/`, `tasks/` — into `~/.claude` (and `~/`) on every machine. Each machine stays byte-identical without hand-copying, and the source-of-truth machine is the only writer. *(The machine-specific sync tooling and manifest are not included in this public copy.)*

---

## Why it's here

Most Claude Code harnesses are either three-line CLAUDE.md files or unshared private lore. This one is neither — it's a complete, documented, primary-source-grounded system, published so other engineers can see how a disciplined production harness is actually assembled. Start with the **[Engineer's Handbook](tasks/HARNESS_HANDBOOK.md)**.

## License

This work is published for viewing and evaluation only. It is **not** open source. All rights are reserved — no permission is granted to use, copy, modify, distribute, or create derivative works from any part of it without prior written permission. See [`LICENSE`](LICENSE).

---

*Built for [Claude Code](https://code.claude.com). © 2026 David Reed. All rights reserved.*
