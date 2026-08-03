# Claude Production Setup — v2.4

**Purpose:** THE operating reference for how David builds software products with Claude.
Supersedes `CLAUDE_BEST_PRACTICES_BASELINE.md` (v1.1). Future newsletters/articles get
triaged AGAINST this doc (§8). On-demand reference — read by humans and explicit triage
sessions, never auto-loaded per turn.

**Created:** 2026-07-06 · **Owner:** David Reed · lives next to `~/tasks/lessons.md`

## §0 Setup map — what lives where

| Layer | Loaded | Files | Job |
|---|---|---|---|
| 0 Always-on | every turn + every subagent | `~/CLAUDE.md` · `<repo>/.claude/CLAUDE.md` · memory `MEMORY.md` index | identity, principles, project pointers — LEAN (§1.2) |
| 1 Auto-triggered | on trigger match | `~/.claude/skills/`: `model-triage` · `loop-engineering` · `graph-orchestration` · `blindspot-pass` · `merge-quiz` · `qa-capture` · `morning-checks` · `session-handoff` · `role-targeted-resume` + superpowers plugin (brainstorming → writing-plans → TDD → verification pipeline) | workflows that must fire without being remembered |
| 2 On-demand | when opened | THIS DOC · `~/tasks/lessons.md` · `<repo>/docs/AGENT_LESSONS.md` · memory files | reference, history, policy |
| 3 Unattended | on schedule | nightly launchd loop (`<your-project>-nightly`) · cloud routines · `morning-checks` reads the receipts | work while asleep, governed by §4 |

Rule of placement: content lives at the CHEAPEST layer that still gets it applied.

## §1 The Golden Rules (era of Opus 4.8 default / Fable 5 by exception — see §3)

These four override everything below when they conflict.

**1.1 State the goal, the why, and the constraints — never the steps.**
Current models plan better than your step list. Anthropic's own migration guide says prior-era prescriptive prompts "reduce output quality."
- *Benefit:* better plans than yours + fewer correction round-trips. In the article that kicked this off, a 22-step migration prompt faithfully executed 3 wrong steps; the goal-only version finished in fewer turns. (✓source)
- *How:* template — "I'm working on [project] for [who], because [what the outcome enables]. Current state: [context]. Constraints: [what must not change / must be true at the end]. [The goal]. Lead with the outcome when you report back."

**1.2 Keep instruction files lean. Every line is a tax and a constraint.**
CLAUDE.md is re-sent every turn and inherited by every subagent (16 parallel subagents × a 2,000-token CLAUDE.md = 32K tokens spent before any work starts). Modern models also follow instructions *literally* — a stale or over-broad rule now gets obeyed even when wrong.
- *Benefit:* SkillMOO research: trimming peripheral instructions improved task pass rate up to **+21 points while cutting inference cost 31.7%** (✓source). Karpathy runs a 65-line CLAUDE.md.
- *How:* CLAUDE.md under ~200 lines; move workflows into on-demand skills; replace brittle facts ("59 endpoints") with pointers ("count the routers, don't trust this file").

**1.3 Never accept "done" without evidence.**
The documented failure mode of long runs is a confident, fabricated status report.
- *Benefit:* Anthropic reports evidence-grounding "nearly eliminated" fabricated status reports in testing (✓source). One caught false "all tests pass" saves a full redo of everything built on it.
- *How:* require a receipt: what changed, where the output is, what was checked (paste the passing line), what still needs review. For subagents, put this in their prompt. For yourself: `verify_stripe_prices.py`-style one-command checks are the gold standard — build one per critical claim.
- **Consolidation trigger** *(v2.3)*: the SECOND ad-hoc verification script in a session is the signal to stop and build the repo-level one-command check (`make verify`: regenerate all inputs → run everything → compare against declared tolerances → timestamped report → exit nonzero on any failure). A third one-off script is harness debt: one real session paid five separate one-off-script failures (stale cached inputs, import side effects, shell word-splitting) that a single stable command would have absorbed.

**1.4 Give Claude a memory surface and keep it pruned.**
You already run the recommended architecture (one lesson per file + an index + `lessons.md`). Fable-class models actually use it — earlier models didn't reliably.
- *Benefit:* ~est: eliminates the 10–20 minutes of context re-establishment per session and prevents repeat mistakes (each recurrence of an L-XXX class error has cost you 2–15 wasted round-trips per your own lessons file).
- *How:* no change needed — your setup is already correct. Update-don't-duplicate; delete wrong lessons; quarterly `consolidate-memory` pass.

## §2 The Build Lifecycle — Map → Plan → Build → Verify → Learn

The unit of advantage is a loop, not a prompt (Shihipar field guide, verified §9). Every
non-trivial build walks these five stages. Each stage names its OWNER — the tool that runs
it — so this section is a map, not a second implementation.

**2.0 PRE-FLIGHT — git hygiene (before touching code).** Sync the local `main` checkout to `origin/main` at session start — `git fetch origin && git reset --hard origin/main` — but ONLY with no un-pushed local work, and confirm the current branch is `main` first (`sync-local-main` memory + L-001). Branch fresh off the synced main for every task; after a PR merges, NEVER continue its branch. **Stop signal:** `* [new branch]` printed on a push you expected to *update* an existing branch means the PR already merged and auto-delete removed it — verify `origin/main`, then open a fresh PR. *(Biggest time-sink of the 2026-07-07 session: 3× git churn from skipping exactly this.)*

**2.1 MAP — close the gap between the prompt and the territory.**
Owner: `superpowers:brainstorming` (context-first; one question at a time = the "interview").
- ⬥ **Blindspot pass** (owner: `blindspot-pass` skill): before unfamiliar or high-stakes
  work, an adversarial sweep for unknown unknowns — legacy couplings, migration order, rate
  limits, permission models, second-order effects. Output: ranked risk table, every risk
  citing files actually read. Runs standalone or as a stage inside brainstorming.
- **References over descriptions:** point Claude at real code, folders, URLs — never a
  verbal sketch of them. Words are lossy compression of taste.
- **Prototype first** for visual / "know it when I see it" work: 3–4 distinct throwaway
  HTML mockups before any spec (owner: brainstorming's visual companion / frontend-design).
  An unknown surfaced in a mockup costs pennies; the same unknown mid-implementation costs
  the rework.

**2.2 PLAN — spec before code.**
Owner: `superpowers:writing-plans`.
- ⬥ **Order the plan by likelihood of change:** data models, type interfaces, user-facing
  flows and copy at the TOP (review these hardest — changing them later cascades);
  mechanical refactors and boilerplate at the BOTTOM (trust without deep review).
- Execute from a fresh session: paste spec + plan in, don't drag the design conversation's
  context into the build (§5.2/§5.5 economics).

**2.3 BUILD — execute with a black box recorder.**
Owners: fresh worktree per workstream (L-009) · `superpowers:test-driven-development` ·
subagent-driven execution for multi-task plans.
- ⬥ **`implementation-notes.md` with a `## Deviations` heading** in the working directory:
  any mid-flight departure from the plan gets one line — what changed, why, conservative
  option taken. Every deviation is an unknown that escaped the Map stage; the file feeds
  2.5 LEARN. No deviations = the file says so (an empty section is a claim, absence is not).

**2.4 VERIFY — evidence, fresh eyes, and (for high stakes) proof of understanding.**
Owners: `superpowers:verification-before-completion` · fresh-context reviewer subagents.
- Reviewers get artifacts (diff, test output, logs), never the worker's summary; graders
  run at effort low (§6.1).
- Receipts: what changed / where / what was checked (paste the passing line) / what needs
  David (§1.3, §4.6).
- ⬥ **Merge quiz** (owner: `merge-quiz` skill) for high-stakes diffs — auth, billing,
  data-loss surface, prod deploy path: an HTML report (context → intuition → what changed)
  ending in a quiz David must pass before merge. Inverts review: when the model wrote more
  code than you can line-read, prove understanding instead of performing it.

**2.5 LEARN — close the loop.**
Owners: `~/tasks/lessons.md` (L-XXX) · `<repo>/docs/AGENT_LESSONS.md` · `qa-capture` ·
memory files (provenance rules, §4.3b).
- Fold `implementation-notes.md` deviations into lessons when they expose a pattern.
- Update-don't-duplicate; delete wrong lessons; prune on the weekly loop.

## §3 Model Routing & Cost (the down-throttle ladder)

The principle: **minimum effective intelligence** — route each task to the cheapest model that can verifiably do it. Pricing anchors: Haiku 4.5 $1/$5 · Sonnet 5 $3/$15 (intro $2/$10 through Aug 31) · Opus 4.8 $5/$25 · Fable 5 $10/$50 per M tokens.

**3.1 The ladder (post-2026-07-07):** **Opus 4.8 is the default top tier** — Fable 5 draws
paid usage credits on top of the subscription and is EXPLICIT-APPROVAL-ONLY for the hardest
bounded judgment tasks (route via `model-triage`). Ladder: Opus for planning, architecture,
synthesis, and final review · Sonnet for the implementation middle · Haiku for anything whose
good output you can describe in advance (extraction, formatting, classification, grading).
- *Benefit:* the 10-80-10 barbell (frontier for first and last 10%, cheap for the 80% middle) is the same shape Coinbase used to **halve their AI bill while token usage grew** (✓source). Haiku is 1/5 to 1/10 the cost of the frontier tier.
- *The test:* "Can I describe what good looks like before the model starts?" Yes → cheap model + review checklist. No → frontier model.
**3.2 In Claude Code, the routing levers are (all doc-verified):** `/model opusplan` (plans on Opus, executes on Sonnet — automatic down-throttle at the plan boundary) · subagent frontmatter `model: haiku|sonnet` (cheap fan-outs from an expensive main session) · Workflow/Agent `effort:` overrides (verifiers at `low`).
**3.3 Effort is a bigger lever than model choice for same-model work.** Default `high`; `xhigh` only for the hardest bounded problems; avoid `max` on long state-carrying sessions — it burns ~5× the reasoning tokens of high and triggers 2×+ more compaction events, which make long agents *forget state* (✓source). One benchmark: Opus 4.8 at medium finished in 8.8 min vs 17.7 at max, at ~half the cost, same outcome (✓source). And low-effort Fable/Opus often beats max-effort previous-gen (✓source: Anthropic).
**3.4 Protect the prompt cache.** Warm-cache input is ~10% of list price (**up to 90% off** ✓source). The rules: static content first, volatile content last; never put timestamps/IDs near the top of a system prompt; don't edit CLAUDE.md mid-session; don't `/clear` casually. Coinbase's cache-hit push (5%→60%) drove most of their savings (✓source).
**3.5 Compress before the expensive model sees it.** Use Haiku to compress retrieved docs/tool output "to essential facts ≤300 words, keeping all names, numbers, decisions" before a Sonnet/Opus pass — **60–80% input reduction** (✓source). Same idea as CareerForge pre-normalizing inputs before eval calls.
**3.6 Watch actual cost-per-outcome, not per-token price.** `/usage` in Claude Code shows what burns quota (MCP servers are silent hogs: 5 servers ≈ 50–75K tokens loaded before your first message ✓source — run `/mcp`, disable unused). One draft documented a "cheap" model costing MORE than the frontier tier on agentic work because it emitted ~43K output tokens per task (✓source). Judge by cost per accepted result.
**3.7 API resilience floor:** console auto-reload ON (your API went dark June 21 out of credits — every cron agent and the CareerForge eval pipeline died silently); cap `max_tokens` on every API call; branch on `stop_reason == "refusal"` for any Fable-5 API call and opt into the Opus fallback. *(v1.1 additions for any future Fable-5 API work, e.g. CareerForge pipeline upgrades:)* `task_budget` (`output_config`, beta `task-budgets-2026-03-13`, floor 20K tokens) gives an agentic loop a visible countdown so it paces and wraps up instead of getting cut mid-file — set it **per cycle**; Fable 5 requires **30-day data retention** (zero-retention orgs get opaque 400s); `temperature`/`top_p`/`thinking` params all 400 — omit them. *(v2.2, refusal mechanics — written for Fable 5 but applies to any refusal-capable model tier:)* **Fallback wiring does not propagate** — `fallbacks` on the top-level request does NOT cover calls made from inside tool execution or sub-agents; every call wires its own. **Log refusals as their own metric** — a refusal is HTTP 200 with `stop_reason: "refusal"` and empty content; error-rate dashboards are blind to it, so count it separately or a degrading pipeline looks healthy. **Canary before committing:** run the *actual prompts* of any refusal-prone workload (security, bio/health, ML-eval) against the target model before building a pipeline on it — a fallback-served response comes from a different, weaker model, and a harness that assumed the requested model always answers degrades silently. (✓source: fable5 repo `refusal-aware-calling`, `fable_scanner canary`.)
**3.8 Skip (documented, rejected):** hosted GLM-5.2 routing — the vendor is on the US Entity List and the same drafts corpus documents resellers harvesting conversation logs. Zero-per-token isn't free if the payment is your code.
**3.9 Tool-layer routing — cheapest reliable layer first (which *tool*, not just which model).** For any external system (GitHub, Railway, Stripe, DNS/email, OAuth providers), reach for the scriptable probe BEFORE theorizing or narrating a dashboard: `gh` · `railway` · `stripe` · `curl` · `dig`. Ladder: **CLI/API → headless script → browser.** The browser (claude-in-chrome / Playwright) is the FALLBACK for surfaces with no other door — visual render checks, dashboard-only config toggles, real user-flow smoke tests — under a hard **2–3-attempt cap** (rabbit-hole guard; §7 already rejects browser-as-automation). *Time rule:* one `curl` of the GitHub authorize URL exposed a wrong `client_id` where dashboard-guessing would have burned the session. **MUST — when the browser IS the only door:** WebFetch the live page/docs first and base every click-step on what's actually there; never describe a third-party UI from memory (the Resend "name the key at creation" trap). *(Elevates the `verify-external-ui` memory to governing.)*

## §4 Unattended Loops (work while you sleep)

Owner: the `loop-engineering` skill — this section is the policy summary; the skill is the procedure.

The safe ramp — don't skip steps (✓source: "loop engineering," multiple drafts, quoting the Claude Code team):

**4.1 Ramp: (1) one reliable manual run → (2) make it a skill → (3) add STATE/receipt files so runs resume → (4) define a hard binary gate (e.g., `pytest` exit 0 — fix flaky tests first) → (5) only then schedule it.**
**4.2 `/goal <condition>` is the primary unattended primitive** (verified in official docs). A cheap grader model checks your finish line after every turn; Claude keeps working until it's met. Condition formula: *measurable end state + stated verification method + "or stop after N turns"* (coding: 25–35 turns). Works headless: `claude -p "/goal ..."`.
**4.2b Four exits, in priority order** *(v1.1 Loop Engineering letter; exit 3 added v2.2)*: (1) checkable success condition; (2) **retry ceiling — same step failing 3× stops the loop and escalates with state** (cycle 4 never fixes it; it starts "fixing" things that weren't broken); (3) **verifier-disagreement ceiling — 3 consecutive maker-vs-verifier disagreements pauses the loop and escalates with both sides' evidence** (the retry ceiling catches a *stuck* loop; this catches a *confidently wrong* one — the L-016 failure class, from the fable5 SOC triage template); (4) budget ceiling **per cycle, not per night** — one confused cycle must not eat the whole window. And each cycle does **ONE bounded unit** of work, not "make progress."
- *Benefit:* replaces an evening of you pressing "continue" with one command. ~est: 1–3 attended hours saved per long task; the turn cap bounds worst-case token spend.
**4.3 State lives on disk, never in the context window.** End every run writing `STATE.md` (decisions / blockers / next steps in structured lines, not prose); start every run reading it. Without it, ~est 85% of a resumed session's early tokens go to rediscovering context (✓source: one draft measured exactly this).
*(v2.4)* **Anything a loop machine-flips lives in JSON, not Markdown.** Feature lists, pass/fail statuses, work queues → `state.json` beside STATE.md; Anthropic found models are "less likely to inappropriately change or overwrite JSON files compared to Markdown files" (✓source: effective-harnesses-for-long-running-agents). STATE.md stays prose for humans; statuses the loop itself mutates get the JSON file, flipped only after the verified check passes.
**4.3b Memory writes get provenance and a verifier gate** *(v1.1)*: every lesson a loop writes carries one provenance line (which cycle, which evidence), and lessons are written **only from verifier-confirmed claims**, never from the worker's own narration. A lesson that can't cite its evidence can't be audited or killed later.
**4.3c Memory-poisoning countermeasures** *(v1.1)*: most poisoning is self-inflicted — one wrong conclusion written as a lesson becomes permanent policy. Countermeasures in order: provenance on every write · verifier-gated writes · a periodic prune that re-tests 3 random lessons against reality and deletes what fails · externally-derived content (scraped pages, tickets, alert payloads) never becomes standing policy without the same evidence bar. "Skip all four and you have a rumor mill with perfect recall."
**4.4 Scheduling options, cheapest-first:** `/schedule` cloud routines (zero infra, runs off-machine) → cron + `claude -p` headless (your machine must be on) → Managed Agents API ($0.08/session-hour + tokens; a 3-topic daily job ≈ **$1–3/month** ✓source). Your upgrade-scan and digest loops already prove this pattern works.
**4.4b Scheduling sharp edges** *(v1.1, doc-sourced via the letter)*: `/loop` is session-scoped and **expires after 7 days** — not for standing loops. Routines: min interval 1 hr, daily run caps, subscription login. **Rate-limited firings are skipped, not retried** — a nightly loop that hits limits silently doesn't run; check run records. **Cron in the 1–3am wall-clock window gets skipped or doubled on DST transitions** — schedule in UTC or outside that window. Managed-Agents `define_outcome` rubric loops: PARKED while subscription-only (API spend).
**4.5 Every loop gets: a budget alert at 2× baseline daily spend, a named kill method, and a hard STOP boundary** (never send/deploy/spend/delete without approval). "A loop running unattended is also a loop spending unattended" — each parallel session draws full rate limits independently (5 parallel = 5× burn ✓source).
**4.6 Receipts over trust:** every unattended run ends with AGENT DONE (what changed / where / what was checked / what needs you) or AGENT BLOCKED (the one specific question). Your L5 eval agent's June 22 draft is the model example — it stopped, wrote 3 precise action items, and waited.
*(v2.3)* AGENT DONE's "what was checked" uses the Evidence Ledger schema (`~/CLAUDE.md`, Polished-Output Checkpoint) — assurance is tiered per field, never the bare word "verified." Additionally, when a model fallback or switch fires mid-run (§3.7), the receipt records which model produced which artifact, and whether pre-switch conclusions were rechecked.
**4.7 Interactive sessions are exempt from loop ceremony.** One-task-per-run and block-on-ambiguity rules are for *unattended* runs. Applying them to interactive Fable/Opus sessions throws away the model's autonomy (this resolves a direct conflict in the drafts corpus).

## §5 Session Effectiveness (interactive work)

**5.1 Write a 5-line brief before any non-trivial task.** Goal, source files, constraints, what NOT to change, done-condition. First-run quality of ~70% is normal; you tighten the brief, and the brief is reusable forever. (✓source: "68% of power users" pattern; multiple drafts)
**5.2 Front-load a well-specified first turn instead of drip-feeding.** Anthropic: ambiguous prompts revealed progressively "reduce token efficiency and sometimes performance." ~est: 20–40% fewer turns on multi-step tasks.
**5.3 Long documents at the TOP of the prompt, your question at the BOTTOM.** Up to **30% response-quality improvement** on 20K+ token inputs (✓source, citing Anthropic guidance).
**5.4 Plan mode only for architecture/ambiguity/irreversibles** — not routine 3-step tasks. The model plans natively now; forced plan-approve cycles add a round-trip each (~est: minutes per task, attention cost higher than token cost).
**5.5 Use subagents for research and bulk reading; keep your main context clean.** Each subagent gets a fresh window and returns only the conclusion. Benefit: your main session stays sharp longer and compaction (which loses detail) comes later. You saw this today: two background agents read ~250K characters of drafts; the main session absorbed ~3K tokens of distilled findings. *(v2.2)* **Prefer continuing a live subagent (SendMessage) over spawning a fresh one for related follow-ups** — repeated context loading is the dominant hidden cost of delegation; a long-lived subagent carrying context across related subtasks beats respawn-per-subtask (fable5 repo, `verifier-subagent`).
**5.6 Encode any task you've done 3+ times as a skill.** Anthropic internal data: **47% token reduction** on document workflows when skills replaced re-explained inline prompts (✓source). Write the skill's `description` as trigger phrases you'd actually type, not a label — it's the routing layer.
**5.7 One worktree per parallel workstream.** Two agents sharing a checkout share HEAD — your L-009 lesson documents a subagent amending a foreign commit. `git worktree add` is ~free; un-mingling commits cost you a rebuild.
**5.8 `/compact` with keep/drop instructions instead of `/clear` for related work.** `/clear` resets the prompt cache (cached input is ~10% the price of fresh input, so a warm cache is worth up to **90% off** the reused prefix ✓source). `/clear` only when switching to truly unrelated work.
**5.9 Multi-agent workflows start bounded** *(v2.2)*. The first run of any dynamic workflow targets **ONE bounded slice** with an explicit done-condition ("the auth package; find three risks; verify each with the existing test command") and **reports token spend before scaling** — community token-runaway reports (~est, unverified: 700K+ tokens from one loosely-scoped prompt) make this cheap insurance. Name the orchestration pattern explicitly — *fan-out-and-synthesize / adversarial-verification / generate-and-filter / tournament / loop-until-done* — named patterns produce sharper orchestration scripts. Skip workflows entirely when a single agent can hold the whole task in one window.
**5.10 Compact on a trigger, not a crash** *(2026-07-15)*. In a long interactive session, don't wait for auto-compaction (it silently drops detail — §3.3). At high context on state-carrying work, run `session-handoff` to snapshot state, THEN `/compact` (keep the handoff, drop tool-output noise) — or `/clear` and reload from the handoff + `MEMORY.md`. The handoff is the recall key; compacting without it loses the thread (§4.3: state lives on disk, not the window).

## §6 Quality Levers (high-stakes output)

**6.1 Fresh-context reviewer after generation — the single best quality/cost trade.** Spawn a separate reviewer agent that sees only the diff/artifact, never the builder's reasoning: "Read as a skeptical reviewer. List every issue. Do not fix anything." A measured second-reviewer setup: **52.7% of its comments led to real code changes** (✓source). *(v1.1)* Lance Martin (Anthropic) measured the gap directly: fresh-context verifiers caught **~73% of seeded issues vs 7–33% for self-critique in the same context** (✓source). Two rules: graders run at `effort: low` (judging evidence is cheaper than producing it), and **graders get artifacts — diffs, test output, logs — never the worker's summary**; a grader reading the story instead of the evidence is self-review with more steps.
**6.2 Reviewers must report everything and filter downstream.** Modern models obey "only report high-severity" literally and suppress real findings. Ask for every finding + confidence + severity; you (or a second cheap pass) do the filtering (✓source: Anthropic migration guide).
**6.3 Outline before draft on any long document.** You pay for prose generation once instead of twice. ~est: 30–50% output-token savings on documents that would otherwise need a structural rewrite; the STORM research behind it measured **+25 points on organization** (✓source).
**6.4 Evals from your own real tasks.** 5–10 real cases with pass bars; every beta-tester correction becomes an eval case. This is exactly the CareerForge L5 harness design — the same discipline applies to your personal workflows before switching models or prompts.
**6.5 Install the official security plugin** for anything production-facing: `/plugin install security-guidance@claude-plugins-official`. Internal teams: **30–40% fewer security PR comments** (✓source). Directly relevant to CareerForge (auth, billing, user data).
**6.6 Boundaries beat vigilance.** Permission-scope by risk tier: reads free; writes logged; deploys/sends/spends/deletes always gated. Anything "always run X after Y" belongs in a hook (deterministic), not a prompt instruction (probabilistic). *(v2.2)* **Reader/actor quarantine:** an agent that ingests untrusted external content (scraped pages, emails, tickets, alert payloads) runs with read-only tools; the agent holding write/deploy power never parses raw untrusted input — a reader can't be tricked into doing what it has no power to do. Applies to any model tier.
**6.7 Merge quiz for high-stakes merges.** See §2.4. The quiz is the quality gate of last
resort on changes where a plausible-looking diff can hide an expensive wrong turn — you
don't merge until you can answer for the change. Owner: `merge-quiz` skill.
**6.8 Blind oracle for computational correctness** *(v2.3)*. §6.1's fresh-context reviewer still *sees the implementation* — so an implementer who misreads the business rule in both the code AND its expected-value generator produces a perfect, wrong match that the reviewer confirms (common-mode error; the "24/24 metrics" trap). For any numeric/derived-output work, two layers: (a) **floor, always** — 3–5 hand-calculated golden fixtures per model/feature, worked from the requirement by David or the main session BEFORE the implementer runs; (b) **scale** — a separate oracle agent that receives ONLY the written requirements + input data (never the implementation, never the first oracle) and derives expected outputs independently. Caveat: two same-family agents can converge on the same misreading of an ambiguous requirement — hand-calculated fixtures are the true independent anchor; agent-vs-agent agreement *upgrades* confidence, never establishes it. And metric counts are not coverage: every threshold gets at/above/below cases, every lookup a missing-row case, every money/precision type an exact-rounding case, every declared tolerance a just-inside/just-outside pair.
**6.9 Research "verified" is gated on a claim table** *(v2.3)*. A research deliverable may be labeled *verified* only when every executive-level claim has a row: claim / source / pub date / primary-or-secondary / VERIFIED–PARTLY–CONTRADICTED (the §9 pattern, applied at delivery time, owner: `deep-research` skill for new work). Anything less is labeled **"synthesized, spot-checked (N of M claims)"**. "33 cited sources" is a volume signal, not a correctness signal.

## §7 Rejected / Superseded Practices (do not re-adopt)

One line each — if a future draft recommends these, it's outdated on arrival:

- **Step-by-step / XML reasoning scaffolds, "think step by step"** — degrades Fable/Opus-4.8 output (Anthropic, ✓). Keep XML only for data payloads.
- **`budget_tokens` thinking budgets** — removed from the API on 4.7+; returns a 400.
- **`temperature`/`top_p` tuning** — removed on current frontier models; steer with prompts.
- **Pasting "boundary/autonomy/grounded-progress" prompt blocks into Claude Code sessions** — already built into the harness system prompt; duplication adds weight and conflict risk. (They DO belong in raw-API system prompts and subagent prompts.)
- **One comprehensive CLAUDE.md as "free cached context"** — caching discounts it, doesn't zero it, and subagents multiply it. Lean + skills wins (§1.2 numbers).
- **Hosted GLM-5.2 / Entity-List vendors as cheap Claude Code backends** — data-sovereignty risk documented in the same corpus that recommended it (§3.8).
- **Obsidian "second brain" as a new memory layer** — duplicates the existing memory-file system; adding a second memory store creates drift, not recall.
- **"/remote-control" as an automation feature** — it's just browser access to a session; the unattended primitives are `/goal`, `/schedule`, headless `-p`.
- **One-task-per-run for interactive sessions** — unattended-only discipline (§4.7).
- **Old model tier-lists (Opus 4.7-era playbooks, May 2026)** — superseded; keep only their durable shape (route cheap, verify always).
- **`--bare` for headless `claude -p` runs** — docs recommend it for scripted calls (reproducibility), but it skips keychain auth and requires `ANTHROPIC_API_KEY`; on David's subscription-only/no-API-spend setup it breaks auth entirely. Revisit only if API spend is approved (2026-07-16 audit).
- **Wholesale install of third-party skills whose triggers collide with an installed skill**
  (e.g. the newsletter's `explore-unknowns` vs `superpowers:brainstorming` — both trigger on
  "ambiguous/high-stakes/underspecified") — graft the genuinely-new moves instead. Two skills
  with one trigger degrade both.
- **`send_to_user` client-side tool pattern** — the Claude Code harness already surfaces
  mid-run files/messages (SendUserFile, notifications); duplication adds weight.
- **"Billed at Opus rates" as the full fallback story** — fallback input tokens bill at Opus
  cache-read rates (~10% of base) via fallback credit (Anthropic cookbook, §9); don't
  over-budget from the simplified claim.

## §8 How to Update This Doc (the append workflow)

When new Upgrade Scan / Digest drafts accumulate (suggested cadence: weekly, or run it as a loop):

1. Open a Claude session: *"Triage my Gmail drafts newer than [last-triage date] against `~/tasks/CLAUDE_SETUP.md`. For each recommendation: DUPLICATE (already in this doc — cite section), REJECTED (matches §7 — say which line), CONFLICT (contradicts a section — show both), or NEW (propose the section it joins, with benefit quantified). Propose diffs; do not edit without my approval."*
2. Approve/decline the proposed merges. New rejects get a §7 line so they're auto-filtered next time.
3. Bump the version + date below.

This is deliberately propose-only (same governance as your qa-capture loop): this doc only changes with your sign-off.

## §9 Honesty notes — source verification records

**Beliūnas "Most Practical Guide to Claude Fable 5" (2026-07-06), fact-checked 2026-07-06
by a fresh-context web agent against primary sources. 7 VERIFIED / 2 PARTLY / 0 CONTRADICTED:**

1. Shihipar field guide (2026-07-03, X thread) — VERIFIED; 8 techniques real, some names
   are the newsletter's paraphrases (design-directions≈"prototype first", change-quiz≈"quiz").
2. Fable included ≤50% weekly limits through Jul 7 — VERIFIED (anthropic.com/news/redeploying-fable-5).
3. Pricing $10/$50 vs Opus $5/$25; Mythos Preview ~$25/$125 — VERIFIED (platform.claude.com pricing).
4. `reasoning_extraction` refusal category from show-your-reasoning prompts — VERIFIED
   (platform.claude.com Fable 5 prompting guide). Audit skills/prompts for reflection
   instructions when migrating.
5. Fallback <5% of sessions, stop_reason "refusal" + stop_details — PARTLY: rates and API
   surface verified; "user is notified" unconfirmed; billing is Opus cache-read rates on
   fallback input (cookbook), not plain "Opus rates".
6. Bedrock model card "materially higher" refusals — VERIFIED (AWS docs).
7. Jun 12 export-control suspension, 19 days, Jul 1 restore, >99% classifier — VERIFIED
   (anthropic.com + CNBC).
8. Token-budget visibility → rushing — VERIFIED as guidance, but Anthropic frames it as
   RARE ("avoid surfacing explicit context-budget counts where possible"); newsletter
   dramatized.
9. dzhng/skills provenance of the bundled skill — VERIFIED (repo file exists).

Meta-lesson (recorded): my in-context prior scored several of these claims as embellished;
the fresh-context fact-check overturned me. Verify with evidence, not vibes — in BOTH
directions (baseline §5.1 maker-never-grader applies to skepticism too).

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-07-04 | (baseline) drafts corpus May 9–Jul 4 merged. |
| 1.1 | 2026-07-05 | (baseline) Loop Engineering letter merged; loop-engineering skill. |
| 2.0 | 2026-07-06 | SUPERSEDES baseline. Lifecycle §2 added (blindspot pass, plan ordering, deviations log, merge quiz grafted from Shihipar field guide via Beliūnas letter, fact-checked §9). Post-window routing §3.1. Skills: +blindspot-pass, +merge-quiz, model-triage rebound. |
| 2.1 | 2026-07-07 | Time-efficiency rules from the 2026-07-07 session record: §3.9 tool-layer routing (CLI/API→headless→browser; verify-external-ui elevated to MUST; computer-use bounded as fallback), §2.0 pre-flight git hygiene (sync-main MUST + `* [new branch]` stop signal). Companion: `~/CLAUDE.md` Be Direct gains the explicit-file-path MUST. |
| 2.2 | 2026-07-09 | Triage of kenhuangus/fable5 repo + Beliūnas bundle (~80% DUPLICATE — corpus already merged in v2.0/2.1). Grafts, mechanisms over prose, model-agnostic: §3.7 refusal mechanics (fallback non-propagation, refusal telemetry, canary), §4.2b exit (3) verifier-disagreement ceiling, §5.5 continue-don't-respawn subagents, §5.9 workflow first-slice, §6.6 reader/actor quarantine. New mechanism: `~/.claude/skills/memory-audit/scripts/quarantine_scan.py` (deterministic, zero-token memory anti-poisoning gate; report-only). Companions: memory-audit + loop-engineering skills updated; `~/CLAUDE.md` gains the two always-on nudges (subagent reuse, bounded workflows). Skill collection NOT installed (trigger collisions, §7). Model default: reverting to Opus 4.8 per §3.1 after `/usage` check (owner action). |
| 2.3 | 2026-07-16 | External model review of a 2026-07-15 run triaged (adopt 4 / adapt 3 / reject full-RTM + domain-gate-as-mechanism). Grafts: §1.3 consolidation trigger, §4.6 ledger-receipts + model provenance, §6.8 blind oracle + golden fixtures + boundary floor, §6.9 research claim-table gate. Companion: `~/CLAUDE.md` Evidence Ledger; new per-project `docs/AGENT_LESSONS.md`. |
| 2.4 | 2026-07-16 | Live-verified Anthropic-docs audit (25 claims, deep-research wf_520355c7-ef4) applied: §4.3 JSON-for-machine-flipped-state; §7 --bare rejected (subscription-only auth conflict). Mechanisms shipped outside this doc: settings.json deny floor (.env/secrets/ssh/aws/credentials), preflight hook checks 4-5 (always-on lessons digest + AGENT_LESSONS pointer + empty-memory-store flag), lessons.md diet (red-team queue → own file), new project layer (git init + repo CLAUDE.md). Caching guidance NOT re-verified (research coverage gap — §3.4 unchanged). |
| 2.5 | 2026-08-01 | Graph-orchestration rollout: every spec carries a scaled `## Orchestration` section (rule in `~/CLAUDE.md`); new `graph-orchestration` skill (templates, pattern→Workflow mapping, contracts, invariants) + deterministic preflight gate `orchestration_preflight.sh` (fence-aware, word-boundary, 12-fixture matrix in skills/graph-orchestration/fixtures/). Companions: loop-engineering step (0) spec preflight (conditional, once-only); model-triage tiering pointer. Spec/plan: David_Portfolio docs/superpowers/{specs,plans}/2026-07-31-graph-orchestration-skills*. Lesson L-035 (YAML `#`-in-unquoted-scalar truncation). |
