#!/bin/bash
# SubagentStop hook — flag a subagent's completion claims that arrive WITHOUT evidence.
#
# WHY
# ---
# `claim-auditor.sh` audits the main turn's claims. But a subagent's final message
# is consumed by the PARENT session, which then trusts it and repeats it to the
# user. That is the maker-never-grader gap one level down, and it is worse than
# the top-level case: the parent has no visibility into what the subagent actually
# ran, so a fabricated "all tests pass" from a subagent is laundered into the
# parent's own report and inherits its credibility.
#
# DESIGN — deliberately NOT an LLM call
# ------------------------------------
# claim-auditor spawns `claude -p` because grading a full turn against a whole
# transcript needs judgment. Here that would be the wrong trade: subagents return
# frequently (a fan-out can be 16 at once), so a model call per return is real
# money and real latency for a check that is mostly mechanical.
#
# So this is pure pattern matching on ONE question: does the message assert
# doneness while containing nothing that looks like evidence? That is cheap,
# deterministic, and catches the case that matters — an assertion with no numbers,
# no exit code, no pasted output.
#
# NON-BLOCKING on purpose. It injects context telling the parent to verify before
# repeating. Blocking a subagent mid-fan-out to re-run it is disproportionate to a
# heuristic's confidence, and a false positive would stall real work. The parent
# is a better judge than this regex; the job is to make sure it LOOKS.
#
# Fails open on every path.

set -u

input=$(cat 2>/dev/null) || exit 0
[ -n "$input" ] || exit 0
command -v jq >/dev/null 2>&1 || exit 0

msg=$(jq -r '.last_assistant_message // ""' <<<"$input" 2>/dev/null) || exit 0
atype=$(jq -r '.agent_type // "subagent"' <<<"$input" 2>/dev/null) || atype="subagent"
[ -n "$msg" ] || exit 0

# ── Does it assert doneness? Same vocabulary as claim-auditor + CLAUDE.md's
#    banned-without-a-ledger words, so the two hooks agree on what a claim is.
grep -qiE '\b(all (tests|checks) (pass|green)|tests? pass(ed|ing)?|suite (is )?green|ci (is )?green|now (works|passes)|is (now )?(fixed|working|complete|done)|verified|confirmed working|fully (working|tested)|proven|production[- ]ready|no (issues|problems|errors) found)\b' <<<"$msg" || exit 0

# ── Does it carry anything that could BE evidence? ───────────────────────────
# Any one of: a pass/fail count, an exit code, a file:line citation, a command,
# a diff/stat line, or a quoted block. This is intentionally generous — the goal
# is to catch the bare assertion, not to grade evidence quality. A subagent that
# pasted something gets the benefit of the doubt; the parent still reviews it.
has_evidence=0
grep -qE '[0-9]+ *(passed|failed|passing|failing|tests?|errors?|warnings?)' <<<"$msg" && has_evidence=1
grep -qiE 'exit (code )?[0-9]+|returned [0-9]+|\$\? *= *[0-9]+'            <<<"$msg" && has_evidence=1
grep -qE '[A-Za-z0-9_./-]+\.[A-Za-z]{1,5}:[0-9]+'                          <<<"$msg" && has_evidence=1
grep -qE '^\s*(\$|>|```)'                                                  <<<"$msg" && has_evidence=1
grep -qE '\|\s*[0-9]+ [+-]|[0-9]+ (insertion|deletion|file)s? changed'     <<<"$msg" && has_evidence=1

[ "$has_evidence" -eq 1 ] && exit 0

claim=$(grep -ioE '.{0,60}\b(all (tests|checks) (pass|green)|tests? pass(ed|ing)?|is (now )?(fixed|working|complete|done)|verified|proven|production[- ]ready|no (issues|problems|errors) found)\b.{0,40}' <<<"$msg" | head -1)

jq -n --arg a "$atype" --arg c "${claim:-<claim not extracted>}" '{
  hookSpecificOutput: {
    hookEventName: "SubagentStop",
    additionalContext: ("UNVERIFIED SUBAGENT CLAIM — the `" + $a + "` subagent asserted completion but its final message contains no evidence (no pass/fail counts, no exit code, no file:line, no pasted output, no diffstat).\n\n  near: \"" + $c + "\"\n\nDo NOT repeat this claim as established. Either run the check yourself and paste the output, or report it as the subagent'"'"'s unverified assertion. A subagent'"'"'s confidence is not evidence, and repeating it upward is how an unchecked claim acquires your credibility.")
  }
}'
exit 0
