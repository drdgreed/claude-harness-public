-- automation-discovery corpus schema v1
-- The corpus is the product: durable, queryable, source-referenced.
-- Rows POINT to sources (source_ref); they never carry enough raw content
-- to substitute for them. excerpt is capped to keep it that way.

PRAGMA journal_mode = WAL;

CREATE TABLE IF NOT EXISTS meta (
  key   TEXT PRIMARY KEY,
  value TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS sources (
  id             INTEGER PRIMARY KEY,
  surface        TEXT NOT NULL,            -- e.g. 'claude-code-history', 'slack:#ops', 'linear', 'fs:~/projects'
  kind           TEXT NOT NULL CHECK (kind IN ('ai-history','communication','work-tracking','knowledge','execution','other')),
  access_route   TEXT NOT NULL,            -- how a worker reads it (path, MCP name, CLI, export file)
  coverage_start TEXT,                     -- ISO date the ingested window begins
  coverage_end   TEXT,
  ingested_at    TEXT,
  lane           TEXT,                     -- 'ringer' | 'subagent' | 'sequential'
  status         TEXT NOT NULL DEFAULT 'planned' CHECK (status IN ('planned','ingested','failed','excluded')),
  notes          TEXT
);

CREATE TABLE IF NOT EXISTS events (
  id          INTEGER PRIMARY KEY,
  source_id   INTEGER NOT NULL REFERENCES sources(id),
  source_ref  TEXT NOT NULL,               -- stable pointer: file+line, session id + turn, message ts, ticket id
  occurred_at TEXT,                        -- ISO timestamp or date; NULL only if the source truly has none
  actor       TEXT,                        -- who did/asked it (user, teammate name, 'agent')
  action      TEXT NOT NULL,               -- the human action or request, one plain sentence
  artifact    TEXT,                        -- what resulted (file, answer, tool run, nothing)
  excerpt     TEXT CHECK (excerpt IS NULL OR length(excerpt) <= 240),  -- one verbatim line max
  job_hint    TEXT                         -- worker's guess at the recurring job this belongs to (free text)
);

CREATE INDEX IF NOT EXISTS idx_events_source  ON events(source_id);
CREATE INDEX IF NOT EXISTS idx_events_jobhint ON events(job_hint);

CREATE TABLE IF NOT EXISTS candidates (
  id                INTEGER PRIMARY KEY,
  job               TEXT NOT NULL,         -- one sentence: the recurring job
  event_ids         TEXT NOT NULL,         -- JSON array of events.id supporting it
  independence_note TEXT NOT NULL,         -- why these count as >=3 INDEPENDENT events (separate occasions/items/people)
  consequence       TEXT,                  -- only what the evidence shows; 'unknown' is a valid value
  overlap           TEXT NOT NULL DEFAULT 'unknown',  -- existing-automation overlap: none|adjacent|partial|exact|unknown
  status            TEXT NOT NULL DEFAULT 'proposed' CHECK (status IN ('proposed','audited','rejected','offered'))
);

CREATE TABLE IF NOT EXISTS audit_notes (
  id       INTEGER PRIMARY KEY,
  scope    TEXT NOT NULL,                  -- 'corpus' | 'source:<id>' | 'candidate:<id>' | 'offer:<id>'
  finding  TEXT NOT NULL,
  severity TEXT NOT NULL CHECK (severity IN ('info','warn','block')),
  resolved INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS offers (
  id               INTEGER PRIMARY KEY,
  candidate_id     INTEGER NOT NULL REFERENCES candidates(id),
  title            TEXT NOT NULL,
  what_it_does     TEXT NOT NULL,          -- plain description of the tool being offered
  evidence_query   TEXT,                   -- the SQL the user can run to see the supporting rows
  run_cost         TEXT,                   -- honest cost to run/maintain (time, money, attention)
  receipt_contract TEXT NOT NULL,          -- what proof will exist if built: named checks, defined per offer
  status           TEXT NOT NULL DEFAULT 'offered' CHECK (status IN ('offered','chosen','declined','built'))
);

CREATE TABLE IF NOT EXISTS receipts (
  id             INTEGER PRIMARY KEY,
  offer_id       INTEGER NOT NULL REFERENCES offers(id),
  kind           TEXT NOT NULL,            -- one item from the offer's receipt_contract
  command        TEXT,                     -- exact executed command
  output_excerpt TEXT,                     -- pasted, unedited (truncate long output, note truncation)
  created_at     TEXT NOT NULL
);
