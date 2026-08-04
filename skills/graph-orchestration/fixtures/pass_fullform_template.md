# Spec

## Orchestration

**Pattern:** <one of the seven, or a named composite like diamond>.
**Justification for fan-out:** <why the subtasks are independent>. First run is
BOUNDED: <one slice> only, report token spend before scaling (your operating reference 5.9).

| Node | Responsibility | Effort | Isolation | Output contract |
|---|---|---|---|---|
| <name> | <one responsibility> | low/inherit/high | none / **worktree** | <schema or artifact> |

**Stop rules:** <retry ceiling>.
