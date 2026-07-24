---
name: model-triage
description: Classify a task before starting it — decide whether it deserves the top model tier ("hardest 10%" / Fable-worthy), the Opus default, or cheap delegation (Sonnet/Haiku), and output the exact session configuration. Use when David asks "which model should I use", "is this Fable-worthy", "triage this task", "what tier is this", "how should I run this", or before kicking off any large/expensive piece of work.
---

# Model Triage — route work to the cheapest tier that can verifiably do it

Budget reality (updated 2026-07-06): David is subscription-only — **no discretionary API spend**. The Fable-included window ends **July 7, 2026** (through that date Fable 5 is included ≤50% of weekly limits); after it, Fable 5 draws paid usage credits on top of the subscription. "Top tier" therefore means **Opus 4.8 at high/xhigh effort + plan mode + fresh-context review**. Fable 5 is EXPLICIT-APPROVAL-ONLY: recommend it only for a task this skill scores top-tier AND where Opus has already failed or the one-shot stakes justify paid credits — and say the cost part out loud.

## Step 1 — Score the task (answer each in one line)

1. **Ambiguity** — is the shape of the solution unknown, or could you describe good output before starting?
2. **Failure cost** — if this is subtly wrong, what breaks? (money/auth/user data/public reputation = high)
3. **Horizon** — one sitting, or hours of autonomous multi-step work with state to hold?
4. **Track record** — has a cheaper tier already attempted this and failed or gone in circles?
5. **Reversibility** — easy to redo, or expensive/irreversible once acted on?

## Step 2 — Classify

**TOP TIER — the "hardest 10%"** (≥3 answers point hard: high ambiguity + high failure cost + long horizon, or any prior-tier failure on an important task). Examples: novel architecture with long-term consequences; one-shot build from a full spec; deep multi-system debugging after failed attempts; final pre-ship audit of money/auth paths; large migration planning.
→ Config: `/model opus` + `/effort xhigh`, plan mode ON, and a fresh-context reviewer pass at the end. Escalate to Fable 5 (paid credits) only with David's explicit per-task approval. Write the FULL spec in the first message (goal, why, constraints, done-condition) — top-tier models reward one well-specified turn over drip-fed context.

**OPUS DEFAULT — normal engineering** (moderate ambiguity OR moderate failure cost). Most feature work, refactors, debugging, writing.
→ Config: `/model opus`, effort high (default), no ceremony. Plan mode only if scope is ambiguous.

**DELEGATE CHEAP — known output shape** (you can describe what good looks like before it starts: extraction, formatting, summarization, test boilerplate, doc updates, classification, grading against a rubric).
→ Config: subagent with `model: sonnet` (or `haiku` for pure extraction/formatting) + a review checklist. In workflows: `effort: 'low'` for verifiers and mechanical stages. Never burn top-tier tokens here — Haiku is ~1/10 the cost and adequate by definition when the shape is known.

**Tie-breakers:** unsure between two tiers → take the cheaper one and add a verification step; the check costs less than the tier gap. Task is important AND cheap-tier output is easy to verify → still go cheap (verifiability beats importance for routing).

## Step 3 — Output format (always)

```
TIER: <top | opus-default | delegate-cheap>
WHY: <one sentence citing the deciding factor(s)>
CONFIG: <model + effort + plan mode? + reviewer? + subagent split if any>
VERIFY: <the concrete check that proves the output is good>
```

## Loop routing (when the task is a multi-cycle loop — see `loop-engineering` skill)

Plan on top tier at `xhigh` (a plan error is the most expensive error) → human gate → implement on **Sonnet at medium** (typing out a well-specified plan is not capability-sensitive) → review the diff on top tier at `xhigh` in a **fresh context** (maker-never-grader, applied across models) → gate the merge. Top tier appears exactly twice. Verifier/grader subagents always `effort: low` and receive **artifacts, never the worker's summary**. Inversion check: orchestrator emitting more implementation tokens than coordination tokens = paying top-tier prices for Sonnet work.

## Guardrails

- A task is never "top tier" because it feels important — only because ambiguity × failure-cost × horizon demand it. Prestige is not a routing signal.
- Production CareerForge API calls (eval pipeline) are COGS, not this budget — never route paying-customer traffic decisions through this skill.
- Re-triage if a cheap tier fails twice: two failed cheap attempts cost more than one right-sized attempt.
