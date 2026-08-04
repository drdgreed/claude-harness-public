# Stage 0 — Capability audit

Run as a conversation with the user. The job is to audit the surfaces before what's in them, and to record the result as `sources` rows — not to read any content yet.

1. Propose the default first surface: their AI session history (Claude Code projects directory, Codex sessions, exported ChatGPT history). State the actual paths you find and the date range they cover.
2. Ask what else their work leaves traces in: chat (Slack/Teams export or MCP), tickets (Linear/Jira MCP), repos, docs folders, sent mail exports. For each surface the user names, verify you can actually read it (MCP connected? path exists? export provided?) before recording it. If access is missing, tell the user exactly what to connect or export — do not record a surface you cannot read.
3. Ask what is ALREADY automated — by the user or by teammates. Be explicit that automations running under a human's account are invisible in the traces: in tickets and chat they look exactly like hand-work, and skipping this question produces an offer sheet full of things somebody already built. Record every answer as an `audit_notes` row (scope `existing-automation`, severity `info`, finding = "<job> is already automated by <who> via <what>"). If automation registries exist (cron/launchd, scheduled workflows, n8n/Zapier, an automations directory), offer to ingest them as a surface (kind `execution`) so overlap checks have real evidence.
4. Ask for walls: people, channels, folders, or data classes to exclude. Record each exclusion as a `sources` row with status `excluded` and the reason in `notes`.
5. Ask for the write root (where `corpus.db` and any built tool will live) and the coverage window (default: last 90 days).

For every readable surface, insert a `sources` row: `surface`, `kind` (`ai-history` / `communication` / `work-tracking` / `knowledge` / `execution` / `other`), `access_route` (exact path, MCP name, or export file a worker will use), `coverage_start`, `coverage_end`, status `planned`.

Output contract: the `sources` table is complete; nothing has been ingested; the user has seen the table and the write root and said go. These walls are instructions to agents, not technical controls — if the user needs hard guarantees, they should point workers at exported copies rather than live systems, and you should say that.
