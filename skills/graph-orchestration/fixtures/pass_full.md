# Migrate notification templates

## Orchestration

**Pattern:** diamond (scout → barrier → parallel migrate → adversarial verify → synthesize).
**Justification for fan-out:** 4 non-overlapping directories. First run BOUNDED: group 1 only.

| Node | Responsibility | Effort | Isolation | Output contract |
|---|---|---|---|---|
| Scout | List call sites | low | none (read-only) | JSON site list |
| Migrate-1 | Rewrite group 1 | inherit | **worktree** | branch + test output |

**Stop rules:** verifier refutes twice → halt group, escalate.
