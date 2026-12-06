# Harness Scorecard v1.0 — Reference Fetch Log

**Artifact word count (measured `wc -w` after adversarial-review fixes, 2026-08-08): 3,281** — within the 3,000–4,000 spec target.

All URLs below were fetched successfully via WebFetch on **2026-08-08** in the build session.
Rule enforced: no URL enters the prompt without a successful fetch this session.

| # | URL | Status | Title / note |
|---|-----|--------|--------------|
| R1 | https://platform.claude.com/docs/en/build-with-claude/prompt-caching | OK | "Prompt caching" — cache reads 0.1× base input price; 5-min writes 1.25×; 1-hr writes 2× |
| R2 | https://platform.claude.com/docs/en/about-claude/pricing | OK | "Pricing" — per-model token pricing incl. cache columns; Batch API 50% discount |
| R3 | https://code.claude.com/docs/en/hooks | OK | "Hooks reference" — hook events, config schema, exit codes |
| R4 | https://code.claude.com/docs/en/settings | OK | "Claude Code settings" — settings files and scopes |
| R5 | https://code.claude.com/docs/en/skills | OK | "Extend Claude with skills" — SKILL.md, on-demand loading |
| R6 | https://code.claude.com/docs/en/memory | OK | "How Claude remembers your project" — CLAUDE.md + auto memory; "context, not enforced configuration" |
| R7 | https://code.claude.com/docs/en/best-practices | OK | "Best practices for Claude Code" — verification loops, CLAUDE.md hygiene, parallel sessions |
| R8 | https://code.claude.com/docs/en/sub-agents | OK | "Create custom subagents" — fresh-context delegation |
| R9 | https://code.claude.com/docs/en/permissions | OK | "Configure permissions" — allow/deny rules, tiered permission system |
| R10 | https://code.claude.com/docs/en/headless | OK | "Run Claude Code programmatically" — claude -p, --allowedTools, CI patterns |
| R11 | https://code.claude.com/docs/en/agent-sdk/overview | OK | "Agent SDK overview" |
| R12 | https://www.anthropic.com/engineering/building-effective-agents | OK | "Building Effective AI Agents" — simple composable patterns over frameworks |
| R13 | https://arxiv.org/abs/2306.05685 | OK | Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" — judge biases |
| R14 | https://arxiv.org/abs/2303.16634 | OK | Liu et al., "G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment" — structured/CoT evaluation aligns better with humans |

Redirects resolved at build time (original → final):
- docs.claude.com/en/docs/build-with-claude/prompt-caching → platform.claude.com/docs/en/build-with-claude/prompt-caching (302)
- docs.claude.com/en/docs/claude-code/{hooks,settings,skills,memory} → code.claude.com/docs/en/{hooks,settings,skills,memory} (301)
- www.anthropic.com/engineering/claude-code-best-practices → code.claude.com/docs/en/best-practices (308)
- platform.claude.com/docs/en/agent-sdk/overview → code.claude.com/docs/en/agent-sdk/overview (307)
