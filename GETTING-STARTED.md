# Getting Started

**Who this is for:** someone new to Claude Code who wants to use the skills in this repo. It
assumes you know how to open a terminal and nothing else. Every command is copy-pasteable
exactly as written.

**How long:** about 10 minutes to your first working skill. Read the rest whenever.

---

## Table of contents

1. [What a "harness" even is](#1-what-a-harness-even-is)
2. [Prerequisites](#2-prerequisites)
3. [Your first skill in 60 seconds](#3-your-first-skill-in-60-seconds)
4. [How skills actually work](#4-how-skills-actually-work)
5. [The 16 skills, tiered](#5-the-16-skills-tiered)
6. [Hooks — the risky, interesting layer](#6-hooks--the-risky-interesting-layer)
7. [Your `CLAUDE.md`](#7-your-claudemd)
8. [Troubleshooting](#8-troubleshooting)
9. [Going deeper](#9-going-deeper)

---

## 1. What a "harness" even is

When you type a question into Claude Code, Claude doesn't just see your question. It also sees
a standing setup you configured ahead of time. That setup is the **harness**.

An analogy: your question is the job, and the harness is the workshop — the tools on the
pegboard, the safety rules on the wall, the checklist by the door. Same worker, very different
output depending on the workshop.

There are four kinds of thing in a harness:

| Layer | Lives at | What it is | When Claude reads it |
|---|---|---|---|
| **Instructions** | `~/CLAUDE.md` | Standing rules: how to work, what never to do | **Every single message.** Expensive. |
| **Skills** | `~/.claude/skills/` | Named procedures loaded *only when relevant* | Only when your wording matches the skill's trigger |
| **Hooks** | `~/.claude/hooks/` | Shell scripts that fire on events | On the event, automatically |
| **Settings** | `~/.claude/settings.json` | Permissions, hook registration, environment | At startup |

The organising principle: **content lives at the cheapest layer that still gets it applied.**
Instructions are re-sent on every message, so they stay short. Anything longer becomes a
skill, which costs nothing until the moment it's needed.

`~` means your home folder — on a Mac, `/Users/yourname`. `~/.claude/` is hidden because it
starts with a dot; press `Cmd+Shift+.` in Finder to show hidden files.

---

## 2. Prerequisites

### 2.1 Claude Code

```bash
claude --version
```

If that prints a version, you're set. If it says `command not found`, install it from
**https://code.claude.com/docs** — deliberately not pasted here, because install methods
change and a stale command is worse than a link.

### 2.2 Clone this repo

```bash
git clone https://github.com/<owner>/claude-harness ~/claude-harness
ls ~/claude-harness
```

You should see `skills`, `hooks`, `tasks`, `bin`, plus `CLAUDE.md`, `settings.json`,
`CLAUDE.md.template` and `settings.example.json`.

Two pairs there are easy to confuse:

| File | What it is |
|---|---|
| `CLAUDE.md` | The author's *actual* instruction file — a worked example to read |
| `CLAUDE.md.template` | A blank-slate starter for **you** to fill in (section 7) |
| `settings.json` | The author's actual settings — another worked example |
| `settings.example.json` | An annotated starter, safe to crib from a line at a time |

Read the first of each pair. Copy from the second.

### 2.3 Make sure your skills folder exists

```bash
mkdir -p ~/.claude/skills
```

`mkdir -p` creates it if missing and does nothing if it's already there. Safe either way.

### 2.4 Optional: `jq`

Only needed if you install hooks later (section 6).

```bash
brew install jq
```

---

## 3. Your first skill in 60 seconds

We'll install one skill — `contract-change` — because it has no dependencies, no scripts, and
it's useful on any codebase in any language.

**What it does:** before you rename a function, change an API response shape, or alter a
database column, it walks you through finding *everything that depends on the thing you're
about to move* — including the four categories a find-and-replace always misses.

### Step 1 — Copy the folder

```bash
cp -R ~/claude-harness/skills/contract-change ~/.claude/skills/
```

`cp -R` copies recursively — the folder and everything in it.

### Step 2 — Restart Claude Code

Skills load when a session starts. Quit and reopen, or start a new session.

### Step 3 — Use it

In any code repository, type something like:

```
What's the blast radius if I rename the getUser function?
```

Claude should announce it's using `contract-change`, then walk the five observer classes and
hand you a table.

### Step 4 — Notice what didn't happen

Nothing else on your machine changed. Your `~/CLAUDE.md` is untouched, your settings are
untouched, any other skills you had are still there. If you decide you hate it:

```bash
rm -rf ~/.claude/skills/contract-change
```

...and you're exactly back where you started. That reversibility is why this guide has you
copy files by hand rather than run an installer.

---

## 4. How skills actually work

### 4.1 Anatomy

A skill is a folder containing `SKILL.md`. That's the minimum. Some also carry `references/`
(background docs), `scripts/` (helper programs), or `fixtures/` (test data).

`SKILL.md` opens with **frontmatter** between `---` lines:

```markdown
---
name: contract-change
description: Enumerate the blast radius before changing anything other code
  depends on... Use when the user says "blast radius", "who calls this"...
---
```

Then the body — plain Markdown telling Claude how to do the thing.

### 4.2 The `description` field is the trigger

Claude does **not** read the body of every skill on every message — that would be enormously
wasteful. It reads only each skill's `name` and `description`, and uses the `description` to
decide whether to load the rest.

So `description` is not documentation. It's a matching rule.

**This is the field to edit.** The trigger phrases in this repo are the ones the original
author actually typed. If you'd naturally say "what breaks if I change this?" rather than
"blast radius", add your phrasing to the description. A skill whose trigger doesn't match how
you talk will sit installed and never fire — and nothing errors, so you won't know.

### 4.3 Confirming a skill loaded

Start a fresh session and ask:

```
What skills do you have available?
```

If yours isn't listed, see [Troubleshooting](#8-troubleshooting).

### 4.4 Invoking a skill

Three ways, increasingly direct:

1. **Say something matching the description** — "What's the blast radius of this rename?"
2. **Name it** — "Use the contract-change skill on this."
3. **Slash command** — type `/` and the skill name, if it's set up for one.

Method 2 is your diagnostic: if naming it works but describing the task doesn't, the skill is
installed fine and the trigger wording needs widening.

---

## 5. The 16 skills, tiered

Sorted by how much work it takes to make them yours.

### Tier A — install as-is (11 skills)

Self-contained. No files outside the skill folder.

| Skill | What it does | Why you might want it |
|---|---|---|
| `contract-change` | Enumerates everything depending on a thing before you change it | Best starting point. Any language. |
| `merge-quiz` | Explains a diff, then quizzes you before you may merge | Inverted code review. Genuinely novel. |
| `model-triage` | Picks which model tier a task deserves | Read §Budget first — you must write your own budget line. |
| `migration-safety`¹ | Plans/reviews/debugs schema migrations | Anything with a real database. |
| `phi-boundary` | Traces where regulated health data may flow | Healthcare only. Otherwise a good guardrail example. |
| `graph-orchestration` | Designs a spec's multi-agent structure up front | Advanced. Ships its own scripts and fixtures. |
| `clean-my-ai-harness` | Audits your Claude setup for stale/conflicting instructions | Good to run *before* installing much else. |
| `session-handoff`² | End-of-session summary before clearing context | Useful the first time a session outgrows your memory. |
| `business-model` | Pricing, unit economics, positioning | Non-engineering. Founder-facing. |
| `customer-success` | Onboarding, churn, health scoring | Non-engineering. Founder-facing. |
| `growth-analytics` | Metrics, A/B tests, cohort analysis | Non-engineering. Founder-facing. |

¹ Mentions a helper tool (`~/tasks/bin/ask`) that isn't in this repo. Degrades gracefully —
one suggested command won't exist; everything else works.

² Writes into `~/.claude/handoffs/`, which it creates itself.

Install one:

```bash
cp -R ~/claude-harness/skills/<name> ~/.claude/skills/
```

Install the whole tier:

```bash
for s in contract-change merge-quiz model-triage migration-safety phi-boundary \
         graph-orchestration clean-my-ai-harness session-handoff \
         business-model customer-success growth-analytics; do
  cp -R ~/claude-harness/skills/$s ~/.claude/skills/
done
```

Then restart Claude Code.

> **The three founder skills carry "house rules" sections** near the bottom, added when they
> were adopted. Two of them ask you to write your own policy line — what your product may and
> may not claim, and how numbers that could become marketing copy must be substantiated. They
> ship as prompts, not answers, on purpose.

### Tier B — install, then adapt (4 skills)

Each expects a file that doesn't exist yet on your machine.

| Skill | Wants | What to do |
|---|---|---|
| `blindspot-pass` | `~/tasks/lessons.md` | `mkdir -p ~/tasks && touch ~/tasks/lessons.md`, then start writing your own lessons into it — or delete the reference. |
| `memory-audit` | `~/tasks/lessons.md` + its own `scripts/quarantine_scan.py` | Same file. Script ships inside the skill. Needs Python 3. |
| `qa-capture` | `~/.claude/qa-ledger.jsonl`, its own `qa_log.py`, and a matching directive in your `CLAUDE.md` | The most involved. It's the write-half of a self-improvement loop; without the `CLAUDE.md` half there's nothing to capture. Read before installing. |
| `loop-engineering` | `graph-orchestration` **and** `memory-audit` installed first | **Hard dependency** — it calls their scripts by absolute path. |

That cross-dependency is worth spelling out, because nothing declares it:

```
loop-engineering
  ├── calls ~/.claude/skills/graph-orchestration/scripts/orchestration_preflight.sh
  └── calls ~/.claude/skills/memory-audit/scripts/quarantine_scan.py
```

Install `loop-engineering` alone and it fails partway through with a file-not-found — a
confusing way to learn this.

### Tier C — read it, probably don't run it (1 skill)

| Skill | Why | Read it for |
|---|---|---|
| `automation-discovery` | Expects a parallel fan-out runner and a scheduled-job setup, and builds a SQLite corpus of your work history | The most ambitious thing here — a five-stage pipeline with its own database schema and per-stage worker prompts. Worth reading even if you never run it. |

```bash
open -e ~/claude-harness/skills/automation-discovery/SKILL.md
```

---

## 6. Hooks — the risky, interesting layer

**What a hook is:** a shell script Claude Code runs automatically when something happens. Not
when Claude decides to — the *harness* runs it, every time. That's the point. A hook enforces
what a rule can only request.

The insight behind all six: a rule you have to *remember* fails exactly when you're tired and
deep in a session. A hook doesn't remember. It fires.

**Don't copy the whole folder, and don't copy `settings.example.json` over your settings.**
Install hooks one at a time.

### The six

| Hook | Fires on | What it does | Notes |
|---|---|---|---|
| `pre-bash-guard.sh` | before any Bash command | **Blocks** `git reset --hard` when uncommitted work would be destroyed. **Warns** when a long-running command is piped through `tail` (which buffers, hiding progress). | **Best one to start with.** Needs `jq`. |
| `claim-auditor.sh` | end of turn | If the final message claims "done/passing/working", re-checks it against actual tool output. Absent evidence is a finding. | Adds latency (90s timeout). Spawns a cheap model. |
| `subagent-claim-check.sh` | end of subagent | Same idea one level down — catches an unevidenced "all tests pass" before the parent repeats it to you. | |
| `session-metrics.sh` | session end | Appends one record per session to `~/.claude/harness-metrics.jsonl`. | |
| `turn-failure-log.sh` | turn died on API error | Appends to `~/.claude/harness-failures.jsonl`, so "never ran" and "ran, found nothing" stop looking identical. | |
| `session-preflight.sh` | session start | Memory-poisoning scan, git state check, lessons digest. | Wants `~/tasks/lessons.md` and the `memory-audit` skill. Adapt first. |

A design detail worth noticing, because it's the difference between a hook you keep and one
you rip out in a week: **every one fails open.** Missing `jq`, unparseable input, model
timeout — the hook exits cleanly and gets out of the way.

### Installing one hook

**Step 1 — read it.** They're heavily commented and each explains the incident that caused it:

```bash
open -e ~/claude-harness/hooks/pre-bash-guard.sh
```

**Step 2 — copy and make executable:**

```bash
mkdir -p ~/.claude/hooks
cp ~/claude-harness/hooks/pre-bash-guard.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/pre-bash-guard.sh
```

`chmod +x` marks it runnable. **Skipping this is the most common hook failure** — an
unrunnable hook fails silently and looks exactly like a working one.

**Step 3 — register it.** Hooks don't run just by existing. Open your settings:

```bash
open -e ~/.claude/settings.json
```

If the file doesn't exist, create it containing exactly this:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "~/.claude/hooks/pre-bash-guard.sh" }
        ]
      }
    ]
  }
}
```

If it already exists, add just the `"hooks"` block inside the existing outer `{ }`, keeping
everything else. JSON is picky: commas between items, none after the last, and one missing
brace breaks the file.

`settings.example.json` in this repo shows the registration syntax for all six, annotated.
Read it; don't copy it.

**Step 4 — test.** Restart Claude Code. In a repo with an uncommitted change, ask Claude to
run `git reset --hard origin/main`. The guard should deny it with an explanation.

Nothing happened? Check the three usual suspects: `chmod +x` not applied, wrong path in
`settings.json`, `jq` not installed.

---

## 7. Your `CLAUDE.md`

`~/CLAUDE.md` holds standing instructions sent to Claude on **every message** and inherited by
**every subagent**. It is the most expensive real estate in the harness.

Copy the template and cut hard:

```bash
cp ~/claude-harness/CLAUDE.md.template ~/CLAUDE.md
open -e ~/CLAUDE.md
```

The template's governing rule: **every line must be a counter-default** — something to do
*differently* from what the model does anyway. If a line describes behaviour you'd get for
free, it costs tokens on every message to buy nothing.

The four patterns most worth keeping:

1. **Hard Limits** — things never to do unattended. The strongest: *never weaken, skip, or
   delete an existing test to get to green.*
2. **The Evidence Ledger** — any "done/passing" claim must state the command run, the pasted
   passing line, which scenarios were tested *by name*, and what was **not** tested. Words
   like *verified*, *complete*, *proven* are banned unless the ledger backs them.
3. **Counter-defaults only** — the discipline that keeps the file from bloating. Bloat isn't
   cosmetic; it's the documented cause of Claude ignoring your actual instructions.
4. **The Polished-Output Checkpoint** — before presenting anything that looks finished, append
   its weakest points and the assumption that most changes the result if wrong.

Start with five lines. Add one only when you catch yourself giving the same correction twice.
Aim to stay under 200 lines.

---

## 8. Troubleshooting

### "The skill didn't fire"

1. **You didn't restart.** Skills load at session start.
2. **The `description` doesn't match how you talk.** Section 4.2. Add your phrasing.
3. **It's not where you think.** It must be `~/.claude/skills/<name>/SKILL.md` — a folder
   containing that file, not a loose `.md`.
   ```bash
   ls ~/.claude/skills/
   ls ~/.claude/skills/contract-change/
   ```
4. **The frontmatter is broken.** An unquoted `#` in a YAML value silently truncates
   everything after it — a real bug that was invisible because the skill still *listed*. If a
   description contains `#`, `:`, or `"`, wrap the whole value in double quotes.
5. **Test with a direct invocation** — "Use the contract-change skill." If that works, the
   install is fine and only the trigger wording needs work.

### "A hook isn't running"

1. **Not executable:**
   ```bash
   chmod +x ~/.claude/hooks/*.sh
   ```
2. **Not registered** in `settings.json` (section 6, step 3).
3. **`jq` missing** — several hooks exit silently without it: `brew install jq`
4. **Broken JSON:**
   ```bash
   python3 -m json.tool ~/.claude/settings.json
   ```
   Prints your settings if valid; names the offending line if not.

### "I'm getting permission prompts constantly"

Normal at first. Approve individually, or add patterns to `permissions.allow` in your
settings. `settings.example.json` has a conservative starting list. Add entries deliberately —
that list is a security boundary, and every line pre-authorises a command forever.

### "I think I broke something"

You only ever copied files into `~/.claude/`, so removal is clean:

```bash
rm -rf ~/.claude/skills/<name>     # remove a skill
rm ~/.claude/hooks/<name>.sh       # remove a hook
```

...then take the matching block back out of `settings.json`.

### "How do I know what I changed?"

```bash
ls -la ~/.claude/skills/
ls -la ~/.claude/hooks/
cat ~/.claude/settings.json
```

Those three commands cover the entire surface area of anything this guide asked you to do.

---

## 9. Going deeper

**[`tasks/HARNESS_HANDBOOK.md`](tasks/HARNESS_HANDBOOK.md)** — the theory. The four-layer
model, a file-by-file account of why each piece exists and what it costs, with citations to
Anthropic's published engineering guidance. Read this once you've installed two or three
skills and want to know why they're shaped this way.

**[`tasks/CLAUDE_SETUP.md`](tasks/CLAUDE_SETUP.md)** — the operating reference the handbook
keeps citing: the build lifecycle, the model routing ladder, and the policy governing
unattended runs.

Note that the handbook describes a *fuller* harness than this repo ships — it references a
personal lessons log and scheduled overnight loops that aren't included here. The reasoning
transfers; the file list doesn't.

### A suggested first month

1. **Week 1** — `contract-change` only. Get used to a skill firing.
2. **Week 2** — add `model-triage` and `merge-quiz`. Read the handbook.
3. **Week 3** — install `pre-bash-guard.sh`. Your first hook.
4. **Week 4** — write your own `~/CLAUDE.md`, five lines, from the template. Start a
   `~/tasks/lessons.md` and add an entry the next time you correct Claude on the same thing
   twice.

The point isn't to end up with someone else's harness. It's to end up with yours.

---

## Quick reference

```bash
# install a skill
cp -R ~/claude-harness/skills/<name> ~/.claude/skills/
# ...then restart Claude Code

# install a hook
cp ~/claude-harness/hooks/<name>.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/<name>.sh
# ...then register it in ~/.claude/settings.json, then restart

# validate your settings file
python3 -m json.tool ~/.claude/settings.json

# see what you've installed
ls ~/.claude/skills/ ~/.claude/hooks/

# uninstall
rm -rf ~/.claude/skills/<name>
```
