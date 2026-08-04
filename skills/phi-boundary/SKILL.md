---
name: phi-boundary
description: "Trace and enforce the boundary around regulated health data (PHI/PII) in healthcare code — prior-authorization, clinical, or patient-facing systems. Use when the user says \"PHI\", \"HIPAA\", \"patient data\", \"de-identify\", \"BAA\", \"audit log\", \"PII\", or when working on healthcare projects, or before sending any patient-derived data to a third-party API, LLM, log, analytics tool, or error tracker."
---

# PHI Boundary — where regulated data is allowed to go, and how you prove it

Healthcare work (prior-authorization, clinical decision support, patient-facing
tooling) puts regulated data inside an agentic system whose defining behaviors are
*logging everything* and *calling external APIs*. Those two defaults are exactly
what a PHI boundary forbids. This skill makes the boundary traceable rather than
assumed.

> **This skill is engineering hygiene, not legal advice.** Every conclusion it
> produces is subject to review by qualified counsel and your compliance owner.
> It cannot tell you whether you are compliant; it can tell you where the data
> goes, which is the input to that judgment.

## Step 1 — Name the data before reasoning about it

The 18 HIPAA identifiers are the checklist, but the operational question is
narrower: **which fields in THIS code path derive from a patient?** Write the list
explicitly — field name, source, and whether it is an identifier, a quasi-identifier
(DOB + ZIP + sex re-identifies a large fraction of people), or free text.

Free-text clinical notes are the hardest case: they contain identifiers no schema
declares, so a field-level allowlist does not protect them.

## Step 2 — Trace every exit

PHI leaves through more doors than anyone lists from memory. Sweep all of them:

| Exit | What to check |
|---|---|
| **LLM / external API** | Is there a BAA with this vendor? What is the retention setting? Is the payload minimized to what the task needs? |
| **Logs** | `logger.info(f"...{patient}")`, exception messages, request/response dumps, SQL echo |
| **Error tracking** | Sentry-class tools capture local variables and request bodies **by default** |
| **Analytics / telemetry** | event properties, user traits, session replay |
| **Caches / queues** | Redis payloads, job arguments, dead-letter queues — often unencrypted and long-lived |
| **Fixtures & tests** | real patient data pasted into a test file is a breach that passes CI forever |
| **Backups & exports** | CSVs, debug dumps, `pg_dump` in a ticket attachment |
| **Agent transcripts** | a coding-agent session that read patient rows now has them in a transcript on disk |

Command sweep, not recollection:
```bash
git grep -nE "log(ger)?\.(debug|info|warn|error)" -- <paths touching patient data>
git grep -nE "print\(|console\.log\(" -- <same>
git grep -nE "capture_exception|set_context|set_user|add_breadcrumb"
```

## Step 3 — Minimum necessary, enforced at the call site

The rule that does the most work: **send the least data that accomplishes the
task.** For an LLM call in a prior-auth flow, that usually means a de-identified
or tokenized clinical summary, not the record.

Enforce it structurally, not by discipline:
- a serializer/DTO that *allowlists* fields outbound (deny-by-default — a new PHI
  column must be explicitly added to travel, not explicitly removed)
- one module owns every external call for this domain, so the boundary has a
  single file to review
- redaction runs at the boundary, not at each call site — one place to test

## Step 4 — Reader/actor quarantine still applies (and is sharper here)

`your operating reference` §6.6: the agent ingesting untrusted content runs read-only; the
agent with write/deploy power never parses raw untrusted input. In a clinical
context add the inverse: **an agent holding PHI should not also hold outbound
network capability it does not need.** A reader that cannot call out cannot
exfiltrate, whatever it is persuaded to do.

## Step 5 — Audit trail

Regulated access needs a record answering: who, what record, when, why. If the
system cannot answer that from data it already writes, that is a finding, not a
nice-to-have. Verify the audit write happens on the **read** path too, not only
on mutations — the common gap.

## Step 6 — The deliverable

A boundary table, every row citing a file actually read (`blindspot-pass`
discipline — a fabricated specific destroys the whole artifact):

| Data | Exit path | Protection today | Gap | Handling |
|---|---|---|---|---|
| … | … | … | … | … |

Then the Checkpoint, with the compliance line stated plainly: **what a qualified
human must confirm before this ships.** For anything in this domain, that line is
never empty.

## Hard stops

- Real patient data in a fixture, test, seed file, or commit message.
- PHI to any third-party service without a BAA — including an LLM provider.
- PHI in a log line, exception, or error-tracker payload.
- A de-identification claim that has not been tested against re-identification
  via quasi-identifiers.
- Any of the above discovered in an unattended run: stop, do not "fix and
  continue." Report it.
