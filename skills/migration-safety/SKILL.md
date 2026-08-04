---
name: migration-safety
description: "Plan, review, or debug a database schema migration — Alembic/Django/Prisma/raw SQL. Use when the user says \"migration\", \"alembic\", \"schema change\", \"add a column\", \"backfill\", \"drop a column\", \"migration failed\", \"multiple heads\", or before ANY change that alters a production schema. Also use when a deploy is blocked on a migration."
---

# Migration Safety — the one change you cannot take back

A migration is the highest-consequence edit in the system: it runs once, against
real data, often unattended, and `~/CLAUDE.md` Hard Limits already forbid editing
one in an unattended run. This skill is what makes that limit actionable rather
than merely restrictive.

## Step 0 — Ask the tool that owns the answer (L-034)

Never infer migration state from files. Run the query:

```bash
~/tasks/bin/ask alembic-head [dir]     # non-zero unless EXACTLY one head
alembic heads && alembic current       # or the framework equivalent
```

Multiple heads is a merge problem, not a code problem. **A value that hasn't
changed is a symptom, not a diagnosis** — read the migration history, don't
reconstruct it from filenames.

**L-029, this repo's own scar:** Alembic's `env.py` may read a *different* env var
than the app (`DATABASE_URL_SYNC` vs `DATABASE_URL`). Confirm which URL the
migration tool actually resolves before concluding anything about "the database."

## Step 1 — Classify the change (this decides everything downstream)

| Class | Examples | Safe unattended? | Requires |
|---|---|:-:|---|
| **Additive** | new nullable column, new table, new index `CONCURRENTLY` | still no (Hard Limits) | forward-only check |
| **Backfill** | populate a new column from existing rows | **no** | batching + a resumable cursor; never one giant `UPDATE` |
| **Contracting** | drop column, drop table, rename, narrow a type, add NOT NULL | **never** | expand/contract across ≥2 deploys |
| **Destructive-by-accident** | `DROP` in a downgrade path, `CASCADE`, a rename that is really drop+add | **never** | explicit human sign-off |

**Renames are the classic trap:** most ORMs emit a rename as `DROP` + `ADD`, which
silently discards the data. Read the generated SQL. Autogenerate is a draft, not
an artifact.

## Step 2 — Expand/contract for anything contracting

Never ship a schema change and the code that needs it in one deploy. Three phases:

1. **Expand** — add the new shape. Old code still works; new code tolerates both.
2. **Migrate** — backfill in batches; deploy code that writes both, reads new.
3. **Contract** — only after the old shape has been unread in production for a
   full observation window, drop it.

Between 1 and 3, **the old and new code must both be correct against the same
database**, because a rollback puts the old code back against the new schema.

## Step 3 — Prove the migration is reversible, or declare that it isn't

```bash
alembic upgrade head && alembic downgrade -1 && alembic upgrade head
```

Round-tripping on a *copy of production-shaped data* — not an empty test DB — is
the check. An empty database round-trips anything. If the migration is genuinely
irreversible (a dropped column's data is gone), say so explicitly in the PR and
name the backup that makes it recoverable.

## Step 4 — Locks and duration (the production outage path)

- `ALTER TABLE ... ADD COLUMN` with a **volatile default** rewrites the table and
  holds an exclusive lock. A nullable column with no default does not.
- `CREATE INDEX` locks writes. `CREATE INDEX CONCURRENTLY` does not — and cannot
  run inside a transaction, which most migration frameworks wrap around you by
  default. You must opt out explicitly.
- Adding `NOT NULL` to a populated table scans it. On a large table that is an
  outage.
- Estimate the row count before running: `SELECT reltuples FROM pg_class WHERE
  relname = '<table>'`. A number you did not look up is a guess.

## Step 5 — Blast radius (see the `contract-change` skill)

A schema change is a contract change. Enumerate every reader: ORM models, raw
SQL, views, materialized views, analytics queries, exports, cached serializations,
and any consumer outside this repo. Run that skill's sweep; do not shortcut it
because "it's just a column."

## Step 6 — Convert to a standing goal

A migration that broke something once should never break it silently again. The
covering test the fix introduced becomes a `goals/*.md` predicate (`your ops playbook`
Layer 5, Rule 6). Exit codes, never grep. Cheap and deterministic. No LLM calls.

## Hard stops — escalate, do not proceed

- Any contracting change without a completed expand phase.
- A backfill with no batching, no cursor, or no resume path.
- `alembic heads` showing more than one head.
- A downgrade path containing `DROP` of data that was not backed up.
- Anything in an unattended run — `~/CLAUDE.md` Hard Limits: *migrations are never
  edited unattended.* Stop and queue for review.
