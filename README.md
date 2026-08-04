# claude-harness

A working Claude Code harness — 16 skills, 6 hooks, and the instruction-file patterns that
hold them together. Extracted from a personal setup and genericised, so you can take the
parts that fit and leave the rest.

**New to Claude Code?** Start with **[GETTING-STARTED.md](GETTING-STARTED.md)** — a
step-by-step walkthrough that assumes no prior experience. This README is the map; that file
is the road.

---

## What's here

```
skills/          16 skills — named procedures Claude loads only when relevant
hooks/            6 hooks — shell scripts the harness runs on events, not on Claude's say-so
CLAUDE.md.template   starter for your always-on instruction file
settings.example.json  permissions + hook registration, annotated
docs/HARNESS_HANDBOOK.md  the theory: why each layer exists and what it costs
```

## The idea in one table

Content lives at the **cheapest layer that still gets it applied**.

| Layer | Loaded | Cost |
|---|---|---|
| `~/CLAUDE.md` | every message, inherited by every subagent | paid always — keep ruthlessly short |
| `skills/` | only when the request matches a skill's `description` | ~free until relevant |
| reference docs | only when opened | ~free |
| hooks | on the triggering event | cheap, and not optional once registered |

Most harness bloat comes from putting layer-2 content at layer 0. The handbook covers this
properly.

## Install one skill (the whole quickstart)

```bash
git clone https://github.com/<owner>/claude-harness ~/claude-harness
mkdir -p ~/.claude/skills
cp -R ~/claude-harness/skills/contract-change ~/.claude/skills/
```

Restart Claude Code, then ask it: *"What's the blast radius if I rename this function?"*

That's the entire loop. Everything else in this repo is more of the same, plus the reasoning
for why each piece is shaped the way it is.

## The skills

**Engineering discipline**

| Skill | What it does |
|---|---|
| `contract-change` | Enumerate every dependent before you change a shared signature, schema, or payload |
| `migration-safety` | Plan, review, or debug a database schema migration |
| `merge-quiz` | Inverted code review — a quiz on the diff that you must pass before merging |
| `blindspot-pass` | Adversarial sweep for landmines the request didn't mention |
| `phi-boundary` | Trace where regulated health data (PHI/PII) is allowed to go |

**Working with the model**

| Skill | What it does |
|---|---|
| `model-triage` | Route a task to the cheapest tier that can verifiably do it |
| `loop-engineering` | Design and audit unattended loops — a loop is a policy, not a prompt |
| `graph-orchestration` | Declare a spec's multi-agent structure up front instead of at runtime |
| `session-handoff` | Structured summary before you clear context |
| `memory-audit` | Re-verify a file-based memory store against reality |
| `qa-capture` | Log QA signals and surface matured lessons as proposed rule edits |
| `clean-my-ai-harness` | Audit an existing Claude setup for stale or conflicting instructions |
| `automation-discovery` | Build a corpus of real work traces and propose evidence-backed automations |

**Founder / business** (adapted from a public skill pack, with house rules added)

| Skill | What it does |
|---|---|
| `business-model` | Pricing strategy, unit economics, positioning |
| `customer-success` | Onboarding, churn prevention, health scoring |
| `growth-analytics` | Metrics frameworks, experiments, cohort analysis |

## The hooks

A rule you have to *remember* fails exactly when you're tired. A hook doesn't remember — it
fires. All six fail **open**: if a dependency is missing or input is unparseable, they exit
cleanly and get out of the way, because a guard that blocks work when it's confused is worse
than no guard.

| Hook | Fires on | Does |
|---|---|---|
| `pre-bash-guard.sh` | before any Bash command | **denies** `git reset --hard` when it would destroy uncommitted work; **warns** on long commands piped through `tail` |
| `claim-auditor.sh` | end of turn | re-checks "done/passing" claims against actual tool output |
| `subagent-claim-check.sh` | end of subagent | same, one level down, before the parent repeats the claim |
| `session-preflight.sh` | session start | memory-poisoning scan, git state check, lessons digest |
| `session-metrics.sh` | session end | one observability record per session |
| `turn-failure-log.sh` | turn died on API error | distinguishes "never ran" from "ran, found nothing" |

Start with `pre-bash-guard.sh`. Add others one at a time.

## What this is not

- **Not a framework.** There is nothing to import and no version to track. Copy files.
- **Not an installer.** There is deliberately no script that writes to `~/.claude/` for you;
  the copy commands are short enough to read before you run them.
- **Not tuned to your work.** Every skill's `description` field is a trigger phrase. If the
  wording doesn't match how you actually talk, edit it — that field is the only thing
  deciding whether a skill ever loads.
- **Not verified on a fresh machine.** These files come from a setup where they work daily,
  but the install steps in `GETTING-STARTED.md` have not been walked end-to-end on a clean
  install. Expect to fix a path.

## Provenance

Extracted and genericised from a personal harness. Names, project references, deployment
targets, and one operator-specific skill have been removed; the reasoning and the failure
histories that produced each rule are intact, because that is the part worth reading.

External claims in `docs/HARNESS_HANDBOOK.md` cite Anthropic's published engineering
documentation. Model names, tier availability, and pricing change frequently — verify any
model or cost claim against current docs before relying on it.

## License

<!-- Choose one before publishing. MIT is the usual default for a repo like this. -->
