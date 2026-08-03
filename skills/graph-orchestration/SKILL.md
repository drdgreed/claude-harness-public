---
name: graph-orchestration
description: "Write or review the ## Orchestration section of a spec — graph pattern selection, node table, output contracts, model/effort tiering, and loop-readiness preflight. Use when David says \"orchestration section\", \"graph this spec\", \"make this spec loop-ready\", \"which workflow pattern\", or when writing ANY spec (every spec carries a scaled ## Orchestration section per CLAUDE.md)."
---

# Graph Orchestration — declare the graph in the spec, not at runtime

A spec that doesn't say how work decomposes forces every executor to improvise.
Interactive sessions can ask; unattended ones drift (the failure that motivated this skill: a spec set written brownfield, executed greenfield).
The `## Orchestration` section is the set of answers an unattended executor cannot ask
for: how to split the work, what runs in parallel, who verifies whom, when to stop.

## Part 1 — The rule and the templates

**Every spec carries `## Orchestration`, scaled to the work.** (Mandated in CLAUDE.md,
Working Style.) Its absence is mechanically detectable — see Part 5.

**Small form** — sequential, single-agent work (the common case). Three lines, no
diagram:

```markdown
## Orchestration

Pattern: sequential, single agent. No fan-out — <why, one clause>.
Verification: <the concrete check before commit>; no separate verifier node.
Model: session default, standard effort.
```

**Full form** — used when the spec has ≥2 genuinely independent subtasks or needs
adversarial verification:

````markdown
## Orchestration

**Pattern:** <one of the seven, or a named composite like diamond>.
**Justification for fan-out:** <why the subtasks are independent>. First run is
BOUNDED: <one slice> only, report token spend before scaling (CLAUDE_SETUP §5.9).

```mermaid
graph TD
    <nodes and edges — the topology a reviewer approves before tokens are spent>
```

| Node | Responsibility | Effort | Isolation | Output contract |
|---|---|---|---|---|
| <name> | <one responsibility> | low/inherit/high | none / **worktree** | <schema or artifact> |

**Stop rules:** <retry ceiling, verifier-disagreement ceiling, barrier-violation halt>.
**Not delegated to the graph:** <what stays with David — e.g., merge to main>.
````

Node table columns are fixed: `Node | Responsibility | Effort | Isolation | Output
contract`. Pure data transforms (partition, dedup, flatten) are marked **"plain code,
no agent"** — never burn an agent on list manipulation.

## Part 2 — Pattern selection

**Default: sequential.** Coordination overhead makes graphs slower and costlier for
small tasks. Reach for a graph only when the spec shows ≥2 genuinely independent
subtasks or needs adversarial verification.

| Pattern | Workflow primitive | Pays when |
|---|---|---|
| Sequential | single agent, or chained `agent()` calls | one workstream; the default |
| Router | `model-triage` skill at spec time — not a runtime agent | tiering/dispatch decisions |
| Parallel | `pipeline()` over independent items | items share no state; read-heavy |
| Orchestrator | a Workflow script — the script plans, agents execute | control flow must be deterministic |
| Review loop | create → fresh-context reviewer → revise | quality gate on one artifact; bound with retry ceiling |
| Evaluator | loop-until-dry (stop after K consecutive empty rounds) | unknown-size discovery; fixed counts miss the tail |
| Diamond | parallel finders → plain-code barrier → parallel verifiers → synthesize | findings need independent adversarial verification |

Verifier nodes are prompted to **REFUTE**, not confirm. A `parallel()` barrier is
justified only by genuine cross-item dependency (dedup, early-exit on zero findings) —
otherwise use `pipeline()`.

## Part 3 — Output contracts

Every edge between agents declares a shape:

- Agent→agent edges: a JSON Schema, passed as `agent(prompt, {schema})` — validated
  and retried at the tool layer, so garbage cannot cross silently.
- Terminal nodes: a named artifact — branch name, file path, Evidence Ledger block.
- A node whose output no edge consumes is dead — delete it from the design.

## Part 4 — Invariants (pointers, not restatements)

- Parallel **writer** nodes → worktree isolation, absolute paths pinned in every
  command block (lessons L-015 / L-018). Parallel **readers** never need worktrees —
  mark them `read-only` in the node table.
- First run of any new graph is ONE bounded slice + token-spend report
  (CLAUDE_SETUP §5.9).
- The maker never grades its own work; verifiers run fresh-context at `effort: low`,
  fed artifacts (diffs, test output) — never the worker's summary (`loop-engineering`
  skill).
- Omit `model:` overrides unless the spec explicitly requires a tier; tune `effort`
  first (`model-triage` skill).

## Part 5 — Preflight (the mechanical gate)

```
~/.claude/skills/graph-orchestration/scripts/orchestration_preflight.sh <spec.md>
```

Exit 0 + `PREFLIGHT PASS`, or exit 1 + `PREFLIGHT FAIL: <reason>`. Checks: header
present → section non-empty → a pattern is named → parallel/diamond declares
`worktree` or `read-only`. It deliberately does NOT judge Mermaid validity, schemas,
or table completeness — those are spec-review judgment calls.

**Unattended runners execute the preflight before cycle 1. A failing, missing, or
unreadable script or spec is a FAIL — STOP with AGENT BLOCKED naming the spec. Never
skip the gate.**
