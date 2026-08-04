# The Claude Code Production Harness — Engineer's Handbook

**Purpose.** A complete, transferable description of a production Claude Code harness: every
file, every rule, why it exists, what it costs, and where each practice is grounded in
Anthropic's own documentation. Written so another engineer can institute the same system
without inheriting the archaeology.

**Provenance.** Structure and citations verified 2026-07-16 against live Anthropic docs via a
25-claim adversarially-verified research pass (every claim confirmed 3-0 against primary
sources). Operational evidence comes from this harness's own incident history — cited inline
as case studies. Paths shown as `~/...`; substitute your own.

> ### Read this first
>
> **This handbook describes a fuller harness than this repository ships.** It was written for
> a single operator's complete setup and then genericised. It references files that were
> removed during that process — a personal lessons log, an operating reference, an ops
> playbook, scheduled overnight loops, an eval corpus, and one operator-specific skill.
> Those references now read as `your operating reference`, `your ops playbook`, and
> `~/tasks/lessons.md` (a file you create yourself and fill over time).
>
> **The reasoning transfers; the file list does not.** Read it for *why* each layer exists and
> what it costs, not as an inventory of what you just cloned. For what is actually in this
> repo, see [`../README.md`](../README.md) and
> [`../GETTING-STARTED.md`](../GETTING-STARTED.md).
>
> **Dated claims decay.** Model names, tier availability, pricing, and product limits change
> frequently. Verify anything version- or cost-specific against current documentation before
> relying on it.

---

## Part 1 — Architecture: the four-layer placement model

Everything in the harness lives at exactly one of four layers. The placement rule:
**content lives at the CHEAPEST layer that still gets it applied.**

| Layer | Loaded | Contents | Cost model |
|---|---|---|---|
| 0 Always-on | every turn, inherited by every subagent | `~/CLAUDE.md`, `<repo>/.claude/CLAUDE.md`, memory index | paid on EVERY call — keep ruthlessly lean |
| 1 Auto-triggered | on trigger-phrase match | skills (`~/.claude/skills/`) | paid only when relevant |
| 2 On-demand | when explicitly opened | operating reference, lessons files, memory bodies | ~free until needed |
| 3 Unattended | on schedule | nightly loops, cloud routines | governed by loop policy (Part 4) |

**Why layers:** Anthropic's context-engineering guidance is to "find the smallest set of
high-signal tokens that maximize the likelihood of your desired outcome"
([effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)),
and the Claude Code docs are blunt about the failure mode: "Bloated CLAUDE.md files cause
Claude to ignore your actual instructions"
([best-practices](https://code.claude.com/docs/en/best-practices)). Layer 0 is also
multiplied by every subagent you spawn — a 2,000-token CLAUDE.md across 16 parallel
subagents is 32K tokens spent before any work starts.

**The placement test** (from the same doc): for each Layer-0 line ask *"Would removing this
cause Claude to make mistakes?"* If not, cut it or push it down a layer.

---

## Part 2 — File-by-file inventory

### 2.1 `~/CLAUDE.md` — global identity and hard limits (Layer 0)

**What:** ~175 lines. Engineer persona, hard limits for unattended work, core principles
(verify empirically, KISS/YAGNI), communication standards, the self-improvement loop
pointers, the Polished-Output Checkpoint, and the **Evidence Ledger**.

**Key rules and their grounding:**

- **Hard limits block** ("never weaken, skip, or delete an existing test to get to green";
  auth/billing/migrations never edited unattended; done requires verification output).
  Anthropic's own long-running-agent harness uses the same prohibition verbatim: "It is
  unacceptable to remove or edit tests because this could lead to missing or buggy
  functionality" ([effective-harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)).
- **Evidence Ledger** — every completion claim must state, as a fixed schema: Implemented /
  Compiled & ran (paste the passing line) / Scenarios tested (named, never counts) / Not
  tested / Domain validity / Production ready. Banned words without ledger backing:
  *verified, proven, fully, complete, independent*. Grounding: "Have Claude show evidence
  rather than asserting success" ([best-practices](https://code.claude.com/docs/en/best-practices)).
  **Why a schema, not prose:** this harness had three prose rules against assurance
  inflation and a 77-minute run still reported "fully verified" — dispositional
  instructions ("be calibrated") lose to fill-the-schema instructions. Case study: the
  fix was adopted 2026-07-16 after an external review documented the inflation.
- **Self-improvement loop** — read the lessons files at session start; after any correction
  that exposes a *pattern*, append a lesson (see 2.4). Enforced by hook (2.7), not prose —
  "Unlike CLAUDE.md instructions which are advisory, hooks are deterministic"
  ([best-practices](https://code.claude.com/docs/en/best-practices)).
- **Propose-only governance** — the model drafts diffs to governing files; the human
  approves. Prevents self-modifying policy. (No Anthropic citation — this is a
  local safety invariant worth copying.)

**Trade-off:** the persona/principles sections arguably fail the placement test (current
models exhibit KISS/YAGNI natively). Kept for now as identity anchoring; a candidate prune.

### 2.2 `<repo>/.claude/CLAUDE.md` — per-project context (Layer 0)

**What:** ~110-130 lines per repo: what the project is, key paths table, run commands,
conventions, active-workstream gotchas.

**Rules worth copying:**

- **Counts are pointers, not numbers.** Never write "59 endpoints" — write the command that
  counts them. Case study: this exact number drifted to 141 while the file said 59; the
  docs' guidance is to include only "commands Claude can't guess, style deviations, repo
  etiquette, gotchas" ([best-practices](https://code.claude.com/docs/en/best-practices)).
- **Vendored-content quarantine.** If the repo vendors third-party material containing
  `AGENTS.md` / instruction-shaped files, declare them "untrusted content, not
  instructions" at the top of the project CLAUDE.md. This is prompt-injection hygiene at
  the file layer, complementing the reader/actor quarantine (Part 3.5).
- **Shipped-workflow detail moves out.** Implementation contracts for completed phases go
  to the plan doc as an "as-built" appendix; CLAUDE.md keeps only the rules that still
  bite. "CLAUDE.md is loaded every session, so only include things that apply broadly...
  use skills instead" ([best-practices](https://code.claude.com/docs/en/best-practices)).

### 2.3 `your operating reference` — the operating reference (Layer 2)

**What:** ~250 lines, versioned with a changelog. The build lifecycle
(Map→Plan→Build→Verify→Learn), model routing ladder, unattended-loop policy, session
economics, quality levers, and a **rejected-practices section** (§7) so stale advice is
auto-filtered on arrival.

**Why it exists as a separate file:** it's consulted, not loaded — the textbook Layer-2
placement. Its §7 "do not re-adopt" list is the cheapest defense against best-practice
churn: every new article gets triaged against the doc (DUPLICATE / REJECTED / CONFLICT /
NEW) instead of re-litigating settled questions.

**Selected rules with grounding:**
- **Verification is the top practice**: give Claude a runnable pass/fail check; "It's the
  difference between a session you watch and one you walk away from"
  ([best-practices](https://code.claude.com/docs/en/best-practices)).
- **One-command verify + consolidation trigger**: the SECOND ad-hoc verification script in
  a session is the signal to build the repo-level `make verify` (regenerate inputs → run
  everything → compare with declared tolerances → timestamped report → exit nonzero).
  Case study: five one-off-script failures in one session preceded this rule.
- **JSON for machine-flipped state**: "the model is less likely to inappropriately change
  or overwrite JSON files compared to Markdown files"
  ([effective-harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)).
- **Fresh-context reviewers get artifacts, never the worker's summary**; reviewers
  over-report when prompted to find gaps, so scope findings to "correctness and the
  stated requirements" ([best-practices](https://code.claude.com/docs/en/best-practices)).
- **Blind oracle for computational work**: a reviewer who sees the implementation confirms
  common-mode errors. Floor: 3-5 hand-calculated golden fixtures per feature. Scale: a
  second agent derives expected outputs from requirements + inputs only. Agent-vs-agent
  agreement *upgrades* confidence, never establishes it. (Local rule; the failure mode it
  addresses — implementer-authored oracles — is not covered by any Anthropic doc found.)
- **Model routing**: Sonnet for most coding, Opus for complex architecture/synthesis, Haiku
  for describable-in-advance subagent tasks ([costs](https://code.claude.com/docs/en/costs),
  [model-config](https://code.claude.com/docs/en/model-config)). The costs doc names "Opus
  left as the default model" as the #1 unexpected-spend cause.

### 2.4 Lessons files — `~/tasks/lessons.md` + `<repo>/docs/AGENT_LESSONS.md`

**What:** append-only incident memory. Every entry: **ID · Date · Cost · Symptom → Cause →
Rule → Recovery**, plus RECURRENCE annotations when a rule gets broken again. Cross-project
process lessons (git discipline, validation, multi-worktree hazards) go in the global file;
repo-specific gotchas (parser quirks, CI traps) go in the repo file.

**Grounding:** this is Anthropic's "structured note-taking / agentic memory" pattern —
"the agent regularly writes notes persisted to memory outside of the context window"
([context-engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents));
Anthropic shipped a file-based memory tool for exactly this, reporting 84% token savings /
39% performance improvement on long tasks with memory + context editing
([context-management](https://www.anthropic.com/news/context-management)).

**Rules that keep it healthy:**
- IDs are append-only and never renumbered (external docs/scripts reference them).
- Task queues do NOT belong here — they go to their own task files.
- The Symptom→Cause→Rule format forces a *mechanical* rule, not a resolution to be careful.
- **Cost field is load-bearing**: it's what convinces a future reader the rule is worth
  obeying.

**Trade-off:** the global file is read at session start and grows monotonically. Mitigation:
a hook injects only the *titles* as recall keys (2.7); full text stays on-demand. At ~2×
current size, split into index + per-lesson files.

### 2.5 Memory stores — one fact per file + index (Layer 0 index, Layer 2 bodies)

**What:** per-project `memory/` dirs: `MEMORY.md` (one-line-per-fact index, always loaded)
plus one file per fact with frontmatter (`type: user|feedback|project|reference`) and a
**provenance line** (which session, what evidence).

**Rules:**
- Update-don't-duplicate; delete wrong memories; the index never holds content.
- Provenance on every write; lessons written only from verifier-confirmed claims, never
  from a worker's own narration.
- Periodic audit (a skill): index↔body sync, cross-file contradictions, ground-truth checks
  on load-bearing facts, plus a deterministic anti-poisoning scan (regex for
  hijack-shaped content, credential-shaped strings) that runs report-only.

**Grounding:** the memory tool docs describe exactly this file-based architecture
([memory-tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)).
**Case study:** the audit discipline is not optional — this harness found one store empty
for an active project and another violating the schema wholesale, both silently.

### 2.6 Skills — `~/.claude/skills/*/SKILL.md` (Layer 1)

**What:** ~10 custom skills (loop engineering, model triage, memory audit, session handoff,
morning checks, QA capture...). Each is a workflow that must fire without being remembered.

**Rules:**
- **Write the `description` as trigger phrases the user would actually type** — it is the
  routing layer. (Skill-authoring best practices, platform.claude.com.)
- Encode any task done 3+ times as a skill.
- Never install a third-party skill whose triggers collide with an installed one — two
  skills with one trigger degrade both.

### 2.7 Hooks — deterministic enforcement (`~/.claude/hooks/`, registered SessionStart)

**What:** `session-preflight.sh` — the single most transferable piece. Checks, mostly
exception-based (silent when clean, so clean sessions pay ~zero tokens):
1. Memory anti-poisoning scan (report-only).
2. Git pre-flight: local main behind origin; current branch tracking a deleted remote.
3. Project health smoke (opt-in per repo: `.claude/preflight-health.sh`, 15s-bounded,
   contract = print nothing when healthy).
4. **Lessons digest (always-on):** injects the lesson *titles* so the "read lessons at
   session start" mandate is deterministic, plus a pointer when the repo has
   `AGENT_LESSONS.md`.
5. Empty-memory-store flag.

**Grounding:** "If Claude already does something correctly without the instruction, delete
it or convert it to a hook... hooks are deterministic and guarantee the action happens"
([best-practices](https://code.claude.com/docs/en/best-practices)).
**The principle: anything "always do X" is a hook, not a sentence.** Sentences are
probabilistic; the probability decays with context length.

### 2.8 `~/.claude/settings.json` — permissions (Layer 0, enforced by the harness itself)

**Structure:** `allow` (broad read/dev-tool list) / `ask` (destructive verbs: `rm -rf`,
force-push, dropdb) / `deny` (secrets floor: `Read(./.env)`, `Read(./.env.*)`,
`Read(./secrets/**)`, `Read(~/.ssh/**)`, `Read(~/.aws/**)`) / autoMode environment notes
(prod targets, genuine-vs-lookalike domains, trusted-repo definition).

**Grounding:** the deny examples come straight from Anthropic's documented pattern
([permissions](https://code.claude.com/docs/en/permissions)). Two semantics every adopter
must internalize ([settings](https://code.claude.com/docs/en/settings)):
1. **Permission rules MERGE across scopes and evaluate deny-first** — a user-level deny
   blocks a project-level allow. So the secrets floor belongs at *user* scope: it costs
   nothing and no repo can override it.
2. Read/Edit denies bind the agent layer only, not arbitrary subprocesses — the sandbox is
   the OS-level complement.

**Trade-off (deliberate):** the allow list is broad (`rm`, `kill`, `git:*` including push,
`curl`) — a solo-velocity choice that trades blast radius for zero prompt fatigue,
mitigated by the ask-list, the deny floor, and autoMode's prod-target gating. A team
adopting this should narrow `allow` and move more into `ask`. Anthropic's example deny-list
includes `Bash(curl *)`; here curl stays allowed because scriptable probes are the
preferred diagnostic layer — deny it in unattended profiles instead.

### 2.9 Repo verification command — `make verify` (per project)

**What:** one command per repo: regenerate all inputs → run everything → compare against
**declared tolerances** → timestamped machine-readable report → exit nonzero on any failure.

**Build rules proven necessary in practice:**
- Delete outputs BEFORE each run (a compile failure must not "verify" yesterday's outputs).
- Prove the harness **fails correctly** before trusting its green: seed a known drift,
  confirm nonzero exit + named failure + no false positives, restore. A verifier that
  can't fail is decoration.
- Declare the tolerance in the report (exact-match is a shared-assumption trap).

**Grounding:** "Give Claude a check it can run" is the docs' top practice
([best-practices](https://code.claude.com/docs/en/best-practices)); the one-feature/
verified-flip loop discipline comes from
[effective-harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents).

---

## Part 3 — The operating rules that carry the weight

These generalize beyond any file. Each earned its place through a documented failure.

**3.1 Evidence over assertion, everywhere — including shell scripts.** The Evidence Ledger
(2.1) governs the model; the same rule governs deterministic code. Case study: a nightly
loop's receipt said "opened draft PR" while the `gh` call had failed (`command not found` —
launchd PATH) — the receipt asserted success without checking the exit code. And its ledger
snapshot had failed on *every* run behind `2>/dev/null || true`. Rules: gate every success
message on the actual exit code; never `2>/dev/null` a step whose failure you'd want to
know about; `|| true` only with an explicit logged warning.

**3.2 Audit the ref, not the working tree.** Any "is X true on main/production?" question
reads `git show origin/main:<path>`, never the ambient checkout. Grade "file quality on
main" and "checkout drift" as two separate findings. Case study: a harness audit graded a
CLAUDE.md as stale from a checkout 12 commits behind — main had already fixed it.

**3.3 Multi-worktree discipline.** With several live worktrees: branch pointers, HEAD, and
the stash list are shared mutable state. Never `git stash` (patch-file roundtrip instead);
never `commit --amend` in a shared checkout; parallel implementer agents get their OWN
worktrees or run serially; after any parallel dispatch, verify HEAD is still yours. After a
PR merges, its branch is FROZEN — follow-ups start fresh off origin/main (squash-merge
orphans stacked children silently).

**3.4 Fresh-context verification beats self-review.** A separate reviewer that sees only
the artifacts (diff, test output, logs) — never the builder's reasoning. Graders run at low
effort; judging evidence is cheaper than producing it. Ask for ALL findings + severity and
filter downstream — models obey "only report high-severity" literally and suppress real
findings ([best-practices](https://code.claude.com/docs/en/best-practices) carries the
over-reporting caveat; Anthropic's context-engineering post carries the clean-context
subagent architecture, with the caveat that multi-agent is less effective for tightly
interdependent coding and costs ~15x tokens).

**3.5 Reader/actor quarantine.** An agent that ingests untrusted external content (scraped
pages, emails, vendored bundles) runs read-only; the agent holding write/deploy power never
parses raw untrusted input. File-layer complement: the vendored-content quarantine block
(2.2).

**3.6 Verify third-party UIs before instructing, and probe with CLIs before dashboards.**
Tool ladder: CLI/API → headless script → browser (browser is the fallback, 2-3 attempt
cap). Never describe another product's UI from memory.

---

## Part 4 — The unattended loop pattern

The six-part doctrine (each nightly loop maps to it explicitly):
**1 trigger** (launchd/cron/cloud routine) · **2 rules-load** (quarantine-scan lessons
first) · **3 executor** (ONE bounded goal, scoped tools, isolated worktree) ·
**4 verifier** (separate fresh-context zero-tool model grades the diff) ·
**5 memory write** (append-only ledgers, committed to git) · **6 stop check**
(green+verified → draft PR; anything else → BLOCKED receipt).

Grounding: the initializer + incremental-sessions architecture, file-based progress log,
JSON feature list, and one-feature-at-a-time discipline ("critical") are all from
[effective-harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents).
Headless mechanics: `claude -p` with scoped `--allowedTools`; per-invocation cost via
`--output-format json` (`total_cost_usd`) ([headless](https://code.claude.com/docs/en/headless)).

**Local policy on top of Anthropic's:**
- The safe ramp: one reliable manual run → skill → STATE/receipts → hard binary gate →
  only then schedule. Never skip steps.
- Four exits, priority order: success condition · retry ceiling (same step failing 3×
  stops and escalates) · verifier-disagreement ceiling (3 consecutive maker/verifier
  splits pauses — catches *confidently wrong*, not just stuck) · budget ceiling per cycle.
- Receipts: every run ends AGENT DONE (what changed / where / what was checked / what
  needs the human) or AGENT BLOCKED (the one specific question).
- An earned-autonomy trust ledger (runs/passes per category) gates what the loop may do;
  demotion on pass-rate drop pages the human. Promotion to merge-rights never happens —
  the merge decision stays human.
- **Caveat for subscription-only setups:** the docs recommend `--bare` for scripted runs,
  but it skips keychain auth and requires `ANTHROPIC_API_KEY` — unusable without API
  billing. Know which auth your loop uses before adopting.
- launchd/cron sharp edges: bare PATH (export explicitly; preflight `command -v` every
  binary you call), 1-3am DST window, rate-limited firings are skipped not retried.

---

## Part 5 — Honest trade-offs (what a team should change)

| Choice here | Why (solo) | Team alternative |
|---|---|---|
| Broad `allow` list | zero prompt fatigue | narrow allow, more `ask`, sandbox on |
| Propose-only self-governance | one human is the review board | PRs + CODEOWNERS on harness files |
| Prose + hook hybrid enforcement | hooks only for the highest-value invariants | more hooks; CI checks on instruction files |
| Per-project memory stores | matches Claude Code's layout | central store risks; keep per-project, add shared index |
| curl allowed | CLI-first diagnostics | deny curl in unattended profiles (docs' default) |
| No agent teams | experimental, disabled by default; subagents cover the need ([agent-teams](https://code.claude.com/docs/en/agent-teams)) | same — revisit when teams exit experimental |

---

## Part 6 — Adoption path for a new engineer

**Day 1 (~2 hours):**
1. Write a ≤200-line `~/CLAUDE.md`: hard limits + Evidence Ledger + lessons-file pointer.
2. Add the settings deny floor (secrets/SSH/cloud creds) at user scope. Smoke-test it in a
   fresh session (ask Claude to read `~/.ssh/config` — expect refusal).
3. Create empty `~/tasks/lessons.md` with the entry format at the top.

**Week 1:**
4. Install the SessionStart preflight hook (start with git pre-flight + lessons digest).
5. Per active repo: a lean `.claude/CLAUDE.md` (paths, commands, gotchas — counts as
   pointers) and `docs/AGENT_LESSONS.md`.
6. Build `make verify` in your main repo, and prove it fails correctly.

**Month 1:**
7. Convert your 3 most-repeated workflows into skills with trigger-phrase descriptions.
8. Stand up one nightly loop through the full ramp (manual → skill → receipts → gate →
   schedule), with the six-part doctrine and BLOCKED-not-DONE receipts.
9. Schedule the memory audit and a periodic fresh-context harness re-audit.

The order matters: each step's value is provable before the next step's complexity.

---

## Part 7 — Current known gaps and open questions

**Gaps (recommendations, not yet done):**
1. ~~Deny rules runtime-unverified~~ **CLOSED 2026-07-17**: smoke-tested via fresh headless
   sessions — `~/.ssh/known_hosts` DENIED, `./.env` in a repo dir DENIED, control read of a
   benign file succeeded (deny is not over-broad). Tilde paths bind correctly.
2. No deterministic Stop-hook verification gate for unattended runs — `/goal` conditions
   are evaluator-based (probabilistic); the docs note Stop hooks give the hard guarantee.
3. `~/CLAUDE.md` persona/principles prune (placement-test candidates) — pending owner call.
4. Prompt-caching guidance in the operating reference is the one section NOT re-verified
   against current docs (research fetches hit server errors) — needs a follow-up pass.
5. The blind-oracle layer (golden fixtures + requirements-only oracle) is policy but not
   yet practiced in the newest repo's verify harness.

**Open questions for the owner:**
- Who is the receiving engineer, and are they on subscription or API billing? (Changes the
  headless-auth guidance and whether `--bare`/`dontAsk` patterns apply.)
- Should this handbook live in a shared repo/gist so it can be versioned and PR'd against,
  rather than a local file?
- Two memory deletions and the Timecone-remote decision are still awaiting your call.

---

## Source index (all verified live 2026-07-16)

| Source | Used for |
|---|---|
| [code.claude.com/docs/en/best-practices](https://code.claude.com/docs/en/best-practices) | CLAUDE.md concision test, hooks-over-instructions, verification-first, evidence-over-assertion, reviewer over-reporting |
| [code.claude.com/docs/en/costs](https://code.claude.com/docs/en/costs) | <200-line aim, model routing, Opus-default cost trap |
| [code.claude.com/docs/en/settings](https://code.claude.com/docs/en/settings) / [permissions](https://code.claude.com/docs/en/permissions) | scope precedence, deny-first merging, documented deny patterns, sandbox caveat |
| [code.claude.com/docs/en/headless](https://code.claude.com/docs/en/headless) | `claude -p`, `--allowedTools`, `--bare` + keychain caveat, JSON cost output |
| [code.claude.com/docs/en/agent-teams](https://code.claude.com/docs/en/agent-teams) | teams experimental, subagents preferred for dependent work |
| [anthropic.com/engineering/effective-harnesses-for-long-running-agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) | loop architecture, JSON state, one-feature discipline, never-remove-tests |
| [anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | smallest-high-signal-tokens, structured note-taking, subagent clean contexts, 15x multi-agent cost |
| [platform.claude.com — memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) / [context-management](https://www.anthropic.com/news/context-management) | file-based memory architecture, 84%/39% figures |

*Maintenance: this handbook is Layer 2 (on-demand). Re-verify the source index quarterly —
Claude Code ships weekly and at least one flagged behavior (`--bare` becoming the `-p`
default) is announced to change.*
