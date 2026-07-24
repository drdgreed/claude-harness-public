# Stage 2 — Corpus audit worker

Parameters: DB `{{DB_PATH}}`, audit focus `{{FOCUS}}` (one of: coverage, fabrication, candidates).

You are a fresh auditor. You did not ingest this corpus. You own exactly: `audit_notes` rows, and (for the `candidates` focus) `candidates` rows. Read-only everywhere else.

## Focus: coverage
Compare what Stage 0 promised (`sources` where status is `planned`/`ingested`/`failed`) against what exists. Flag: sources that failed or ingested suspiciously few rows, coverage windows shorter than recorded, surfaces the events themselves reference but nobody ingested (e.g. events that mention tickets when no work-tracking source exists). Severity `warn` for gaps, `block` only if the corpus misrepresents its own coverage.

## Focus: fabrication
Sample at least 10 `events` rows across every source (all of them if fewer). Resolve each `source_ref` and confirm the referenced thing exists and plausibly supports the row. A ref that cannot be resolved is severity `block` on that source. Also flag excerpt-wall violations (names/content that should have been redacted).

## Focus: candidates
Cluster events by `job_hint` and your own reading of `action`s. For each real recurring job, write a `candidates` row:

- `job` — one sentence.
- `event_ids` — the supporting event ids (JSON array).
- `independence_note` — why these are ≥3 INDEPENDENT events: separate occasions, separate work items, and at least two distinct people or cycles when available. Same thread/ticket/session = one event. If a cluster fails this gate, it is not a candidate — note it in `audit_notes` as `info` ("recurred twice; would qualify if it happens again") instead.
- `consequence` — only what the events show. `unknown` is the honest default.
- `overlap` — check BOTH the corpus (bot actors, scheduled artifacts) AND the Stage 0 `existing-automation` audit notes. Automations that run under a human's account leave traces indistinguishable from hand-work, so absence of bot evidence proves nothing: when the job could plausibly already be covered and you cannot verify, write `unknown` — never `none`.

Status `audited` for survivors. If NOTHING survives the gate, write one `audit_notes` row (scope `corpus`, severity `info`) saying so, listing the near-misses and what traces would qualify them — the orchestrator will deliver the too-thin report. Do not lower the bar to have something to show.

Hard rules: quote nothing longer than the rows already contain; never edit `events` or `sources`; every finding names the rows it is about.
