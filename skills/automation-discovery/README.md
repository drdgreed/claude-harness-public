# automation-discovery

Your agent builds a durable, queryable map of your real work from the traces it leaves — AI session history first, then chat, tickets, and files if you point at them — audits that map, and offers you 2–5 evidence-backed automations to choose from. You pick; it builds only that, and proves it with the receipts the offer promised. It never decides for you, and it refuses honestly when your traces are too thin to support a claim.

**What you need:** an agent that can read files, run commands, and load a skill folder (Claude Code, Codex, or similar), Python 3.10+, and about an hour for a first run. Fan-out (parallel workers for ingestion) uses [Ringer](https://unlock-ai.natebjones.com/guides/ringer) if you have it, your agent's built-in subagents if you don't, or runs sequentially as a fallback.

**Install:** the easiest way is to hand this folder (or the zip) to your agent and say "install this skill for the setup I'm running" — it will put the files where your particular agent looks for skills and adapt the fan-out lane to what you have. Manual route: copy this directory into your agent's skills folder as `automation-discovery` and refresh its skill index.

**Invoke:** "Use automation-discovery. Start with my AI session history; my write root is ~/automation-discovery-run."

**What you keep:** `corpus.db` — a normalized, source-referenced history of your recurring work (reusable far beyond this run) — plus the offer sheet, the built tool if you chose one, and its executed receipts.

Layout: `SKILL.md` (orchestration: five stages, two human gates, three fan-out lanes) · `schema.sql` · `prompts/` (one brief per stage, lane-agnostic) · `scripts/` (init, validate, Ringer manifest generator, markdown export).
