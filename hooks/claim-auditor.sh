#!/bin/bash
# Stop hook — audits completion claims against actual tool output.
#
# WHY
# ---
# CLAUDE.md already requires an Evidence Ledger for any "done / passing /
# working" claim. That requirement was self-certified, which is the
# maker-grading-their-own-work problem the loop-engineering skill warns about:
# fresh-context verifiers caught ~73% of seeded issues vs 7-33% for
# self-critique (Lance Martin, 2026-06).
#
# On 2026-08-03 a single session produced six instances of one pattern -- a
# check that reports success without actually checking:
#   - freshness agent silently skipped unresolvable paths
#   - skipLibCheck swallowed .d.ts parse errors, degrading types to `any`
#   - the eval harness read os.environ and ignored a valid key in .env
#   - a payment-client test mock returned a plain dict, so it could never observe the
#     typed-object regression it existed to catch
#   - this repo's own pre-bash-guard unit tests passed while the live `git -C`
#     form sailed through
#   - the eval harness exited 0 after 50/50 cases errored
# Two of those were claimed as verified in prose before being checked.
#
# DESIGN
# ------
# * Fires only when the final message actually contains a completion claim.
#   No claim -> exit 0 immediately, zero cost, zero latency.
# * Grades the claim against tool_result output from the transcript -- ARTIFACTS,
#   never the assistant's own summary. Feeding a verifier the narration it is
#   supposed to check reproduces the bug it exists to catch.
# * Uses `claude -p --model claude-haiku-4-5`, which runs on the existing
#   subscription. No API key, no metered spend.
# * The auditor must CITE a specific line of evidence per claim. Absent
#   evidence is a finding, not a pass -- otherwise this becomes instance
#   number seven of the very pattern it was built to stop.
#
# Fails OPEN on every error path (no jq, no CLI, timeout, unparseable output).
# A blocked session is worse than an unaudited one, and this file must never be
# the thing that wedges a turn.

set -u

# Harness-spawned sessions are not the audit target. HARNESS_AGENT_ROLE is set by
# this hook's own grader (claim-auditor) and by the A/B runner (ab-eval). Without
# this, two things go wrong: the auditor audits its own grader recursively, and an
# eval sweep of 72 runs spawns 72 extra Haiku calls to grade prompts that were
# never claims about real work. Interactive sessions leave the var unset.
[ -n "${HARNESS_AGENT_ROLE:-}" ] && exit 0

input=$(cat 2>/dev/null) || exit 0
[ -n "$input" ] || exit 0
command -v jq >/dev/null 2>&1 || exit 0
command -v claude >/dev/null 2>&1 || exit 0

# Never block twice: when this hook blocks, the next Stop sees this true.
active=$(jq -r '.stop_hook_active // false' <<<"$input" 2>/dev/null) || exit 0
[ "$active" = "true" ] && exit 0

msg=$(jq -r '.last_assistant_message // ""' <<<"$input" 2>/dev/null) || exit 0
transcript=$(jq -r '.transcript_path // ""' <<<"$input" 2>/dev/null) || exit 0
[ -n "$msg" ] || exit 0
[ -f "$transcript" ] || exit 0

# ── Does this message actually claim completion? ──────────────────────────────
# Deliberately narrow. The point is to catch assertions of DONE-ness, not every
# mention of a test. CLAUDE.md's banned-without-a-ledger words are included.
if ! grep -qiE '\b(all (tests|checks) (pass|green)|tests? pass(ed|ing)?|suite (is )?green|ci (is )?green|now (works|passes)|is (now )?(fixed|working|complete|done)|verified|confirmed working|fully (working|tested)|proven|production[- ]ready)\b' <<<"$msg"; then
  exit 0
fi

# ── Skip retrospective summaries ──────────────────────────────────────────────
# A handoff or session summary legitimately describes work done across the WHOLE
# session, while the evidence window below only reaches the last ~40 tool
# results. Auditing one is guaranteed to flag correct claims as unsupported --
# it did exactly that twice on 2026-08-03, producing 7 and then 8 false
# positives against 1 real error. A guard with that precision teaches you to
# override it, which is worse than not having it.
if grep -qiE '^#+ *(session )?handoff|^# Session Handoff|## (Where it started|Pick up here|Running state)' <<<"$msg"; then
  exit 0
fi

# ── Gather ARTIFACTS (tool output), never the assistant's prose ───────────────
evidence=$(python3 - "$transcript" <<'PY' 2>/dev/null
import json, sys
rows = []
try:
    with open(sys.argv[1], errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if line:
                try:
                    rows.append(json.loads(line))
                except Exception:
                    pass
except Exception:
    sys.exit(0)

out = []
for r in rows[-400:]:
    if r.get("type") != "user":
        continue
    content = r.get("message", {}).get("content")
    if not isinstance(content, list):
        continue
    for b in content:
        if not isinstance(b, dict) or b.get("type") != "tool_result":
            continue
        txt = b.get("content")
        if isinstance(txt, list):
            txt = " ".join(x.get("text", "") for x in txt if isinstance(x, dict))
        if not isinstance(txt, str) or not txt.strip():
            continue
        out.append(txt.strip()[:1200])

print("\n---\n".join(out[-40:])[:22000])
PY
) || exit 0

[ -n "$evidence" ] || exit 0

read -r -d '' prompt <<PROMPT
You are auditing an engineer's completion claims against the RAW TOOL OUTPUT from their session. Be adversarial and literal. You are not evaluating whether the work is good; only whether each claim is SUPPORTED BY EVIDENCE PRESENT BELOW.

Rules:
- A claim is SUPPORTED only if a specific line in the TOOL OUTPUT demonstrates it (a passing test count, an exit code, a green check, a command result).
- If you cannot point to such a line, the claim is UNSUPPORTED. Absence of evidence is UNSUPPORTED, never SUPPORTED.
- Plans, intentions, and the engineer's own prose are NOT evidence.
- Ignore claims about things explicitly described as unverified, pending, or not tested. Those are honest.
- Be conservative about flagging: only report a claim as UNSUPPORTED if it is a definite assertion that something works/passes/is done AND no supporting line exists.

=== ENGINEER'S CLAIMS (final message) ===
$msg

=== RAW TOOL OUTPUT (the only admissible evidence) ===
$evidence

Reply with STRICT JSON only, no prose, no markdown fence:
{"unsupported":[{"claim":"<short quote>","why":"<what evidence is missing>"}]}
If every claim is supported, reply exactly: {"unsupported":[]}
PROMPT

# HARNESS_AGENT_ROLE tags the nested session so session-metrics.sh can tell this
# grader subprocess apart from real work. Without it the metrics ledger fills with
# 1-turn Haiku records and pollutes exactly the cost-per-outcome numbers it exists
# to produce. Env is inherited by the child, and the child's own SessionEnd hook
# reads it. Found 2026-08-03 when the first two ledger records both turned out to
# be this grader rather than a user session.
raw=$(printf '%s' "$prompt" | HARNESS_AGENT_ROLE=claim-auditor claude -p --model claude-haiku-4-5 2>/dev/null) || exit 0
[ -n "$raw" ] || exit 0

# Strip any markdown fence, then let jq parse. Do NOT try to regex the object
# out of a flattened string: the model pretty-prints, so `{\n  "unsupported"`
# collapses to `{  "unsupported"` and a pattern expecting `{"unsupported"`
# contiguous silently matches nothing. That exact bug made this auditor wave
# through three fabricated claims on its first live test -- the model's
# judgement was right and the shell threw it away.
json=$(sed '/^[[:space:]]*```/d' <<<"$raw")
jq -e 'has("unsupported")' <<<"$json" >/dev/null 2>&1 || exit 0

count=$(jq -r '.unsupported | length' <<<"$json" 2>/dev/null) || exit 0
[ "${count:-0}" -gt 0 ] 2>/dev/null || exit 0

findings=$(jq -r '.unsupported[] | "  - CLAIM: \(.claim)\n    MISSING: \(.why)"' <<<"$json" 2>/dev/null)
[ -n "$findings" ] || exit 0

jq -n --arg f "$findings" '{
  decision: "block",
  reason: ("EVIDENCE AUDIT — a fresh-context reviewer (haiku-4-5) could not find tool output supporting these claims:\n\n" + $f + "\n\nDo one of two things, and do NOT simply restate the claim:\n  1. RUN the check that would prove it, and paste the actual output; or\n  2. WITHDRAW or qualify the claim (\"implemented but not run\", \"passes locally, CI pending\").\n\nThis session produced six separate cases of a check reporting success without actually checking. An unverified claim is how each of them survived.")
}'
exit 0
