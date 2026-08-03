# Small spec

## Orchestration

Pattern: sequential, single agent. No fan-out — parallelism buys nothing for one file.
Verification: covering test run before commit; no separate verifier node.
Model: session default, standard effort.
