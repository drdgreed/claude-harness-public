---
name: qa-capture
description: Use at the end of a work session, during session handoff, or after completing a substantial deliverable, to log QA signals to the Self-QA improvement ledger and surface matured lessons as proposed rule edits. This is the standing procedure behind the "Self-QA Improvement Loop" directive in CLAUDE.md.
---

# QA Capture & Improvement Loop (Phase 1)

Append-only ledger: `~/.claude/qa-ledger.jsonl` — one JSON object per line, **never loaded wholesale** into context (grep, tail, or filter by field). Lines containing `_meta` are headers; skip them when analyzing.

## When to run
At session end / handoff, or right after a substantial deliverable. Keep it lightweight — capture is seconds, not a ceremony. Skip entirely if the session produced nothing loggable.

## Step 1 — Capture (every time)
Append one entry per signal observed this session — **via the locked helper, never a raw `>>`** (other sessions write this file concurrently):

```
python3 ~/.claude/skills/qa-capture/qa_log.py '<one JSON entry>'   # or pipe many lines via stdin
```

The helper takes an exclusive `flock`, validates each line is a JSON object, and refuses the whole batch if any line is malformed. Entry shape:

```json
{"date":"YYYY-MM-DD","project":"<repo or context>","artifact":"<what was produced>","signal_type":"objective|correction|self-check","dimension":"research|planning|spec|execution|risk","outcome":"<what actually happened, terse>","lesson_candidate":"<one-line lesson, or null>"}
```

- **signal_type** — `objective` (a test / build / deploy / runtime result), `correction` (the user corrected me), or `self-check` (a Polished-Output Checkpoint item I raised myself).
- **dimension** — which phase of work the signal is about.
- Be terse and factual; one line per signal. Self-checks are allowed but are the weakest signal — see Step 2.

## Step 2 — Derive (only when a pattern matures)
Scan recent entries. A `lesson_candidate` graduates to a **proposed rule** ONLY when:
1. it has recurred **3+ times** across sessions, AND
2. at least one occurrence is `signal_type: objective` or `correction`.

**A self-check alone never mints a rule** — self-grades share my blind spots, so treat them as hypotheses to confirm against objective signals or user corrections, not as findings.

**Pending decisions (check first):** before deriving fresh, read any `_pending` entries — patterns the user has already reviewed. If one is **pre-approved** and its trigger condition is now met (e.g., its next qualifying hit has landed), apply its recorded `action` directly — do **not** re-ask. If a pattern was deferred without pre-approval, don't re-propose it until its trigger fires. Skip `_pending` and `_meta` lines when counting recurrences.

## Step 3 — Propose (never self-apply)
For a matured lesson, present to the user:
- the pattern, with the ledger entries as evidence;
- the target failure the rule would prevent;
- the exact file + diff — **Phase 1: `CLAUDE.md` only**;
- then **wait for approval**. Never edit governing files autonomously.

## Step 4 — Prune (scheduled — ~monthly, or when the rules block nears its cap)
Propose (for approval) merges, generalizations, or deletions for rules whose target failure no longer recurs, or that have never fired. Keep the rule set **net-bounded** — adding without pruning is precisely what degrades adherence and ossifies scope.

## Health check (kill criterion)
Track whether the user's correction / rework rate trends down across cycles, and whether each rule's target failure stops recurring. If several cycles show no improvement, **flag the whole loop for revert** — the ledger makes that clean.

## Phase 1 scope
Capture + derive + propose against **`CLAUDE.md` only**. Expansion to project `AGENT_LESSONS.md` and skills, plus per-rule efficacy instrumentation, is **Phase 2** — gated on Phase 1 showing the correction rate actually moving.
