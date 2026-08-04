#!/bin/bash
# SessionEnd hook — append one observability record per session to a local ledger.
#
# WHY
# ---
# The harness demands receipts from the model ("evidence over assertion") and
# from unattended loops (AGENT DONE with what-was-checked), but kept NO record of
# its own operation. Three standing rules in this harness were unmeasurable as a
# direct result:
#
#   1. ~/CLAUDE.md, "Claude API Integration Standards": caching is "verified"
#      against `usage.cache_read_input_tokens` — "a zero hit rate across repeated
#      requests means a silent invalidator, not a working cache." Nothing was
#      reading that field for Claude Code's own sessions.
#   2. your operating reference 3.6: "watch actual cost-per-outcome, not per-token price."
#      With no per-session record there is no denominator.
#   3. your operating reference 3.7 / AGENTIC_OS Layer 0: "log refusals as their own metric —
#      a refusal is HTTP 200 with stop_reason: refusal, so error-rate dashboards
#      are blind to it." Also unmeasured.
#
# Claude Code ships full OpenTelemetry (CLAUDE_CODE_ENABLE_TELEMETRY=1 plus an
# OTLP endpoint) which is strictly better — but it needs a collector to point at.
# This is the zero-infrastructure floor: a JSONL ledger on disk, queryable with
# jq, that makes the three rules above checkable TODAY. If a collector ever
# exists, keep both; they answer different questions (fleet vs. this machine).
#
# Reads the transcript ARTIFACT, never the assistant's narration — same rule the
# claim-auditor follows, for the same reason.
#
# Fails OPEN on every path. A metrics writer must never be able to wedge a
# session exit; a missing line in a ledger is cheaper than a hung shell.

set -u

LEDGER="${HARNESS_METRICS_LEDGER:-$HOME/.claude/harness-metrics.jsonl}"

input=$(cat 2>/dev/null) || exit 0
[ -n "$input" ] || exit 0
command -v python3 >/dev/null 2>&1 || exit 0

# The script goes in via -c, the hook JSON goes in via stdin. `python3 - <<PY`
# cannot do both: the heredoc IS stdin, so the payload would have nowhere to go.
SCRIPT=$(cat <<'PY'
import json, os, sys, fcntl, datetime, collections

ledger = sys.argv[1]

try:
    hook = json.load(sys.stdin)
except Exception:
    sys.exit(0)

tpath = hook.get("transcript_path") or ""
if not tpath or not os.path.isfile(tpath):
    sys.exit(0)

tok = collections.Counter()
per_model = collections.defaultdict(collections.Counter)
tools = collections.Counter()
tool_fail = collections.Counter()
refusals = collections.Counter()
api_errors = 0
user_turns = 0
stamps = []

try:
    with open(tpath, errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue

            ts = r.get("timestamp")
            if isinstance(ts, str):
                stamps.append(ts)

            rtype = r.get("type")
            msg = r.get("message") or {}

            if rtype == "assistant":
                model = msg.get("model") or "unknown"
                u = msg.get("usage") or {}
                for k in ("input_tokens", "output_tokens",
                          "cache_read_input_tokens", "cache_creation_input_tokens"):
                    v = u.get(k)
                    if isinstance(v, int):
                        tok[k] += v
                        per_model[model][k] += v

                # A refusal is HTTP 200 with empty content — invisible to error rates.
                sr = msg.get("stop_reason")
                if sr == "refusal":
                    cat = ((msg.get("stop_details") or {}).get("category")) or "unspecified"
                    refusals[cat] += 1

                for b in (msg.get("content") or []):
                    if isinstance(b, dict) and b.get("type") == "tool_use":
                        tools[b.get("name") or "?"] += 1

            elif rtype == "user":
                content = msg.get("content")
                if isinstance(content, str):
                    user_turns += 1
                elif isinstance(content, list):
                    saw_result = False
                    for b in content:
                        if not isinstance(b, dict):
                            continue
                        if b.get("type") == "tool_result":
                            saw_result = True
                            if b.get("is_error"):
                                tool_fail[b.get("name") or "?"] += 1
                        elif b.get("type") == "text":
                            pass
                    if not saw_result:
                        user_turns += 1
except Exception:
    sys.exit(0)

warm = tok["cache_read_input_tokens"]
cold = tok["cache_creation_input_tokens"] + tok["input_tokens"]
total_in = warm + cold
# The number CLAUDE.md's caching rule is actually about. 0.0 across repeated
# sessions is the silent-invalidator signal, not a quiet success.
cache_hit_rate = round(warm / total_in, 4) if total_in else None

rec = {
    "ended": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
    # "interactive" unless a harness component spawned this session. Hook-spawned
    # graders (claim-auditor's `claude -p`) end like any other session and would
    # otherwise be counted as work — the ledger's first two records were both that
    # grader. Filter with: jq 'select(.role=="interactive")' harness-metrics.jsonl
    "role": os.environ.get("HARNESS_AGENT_ROLE", "interactive"),
    "session_id": hook.get("session_id"),
    "cwd": hook.get("cwd"),
    "exit_reason": hook.get("exit_reason"),
    "permission_mode": hook.get("permission_mode"),
    "first_event": min(stamps) if stamps else None,
    "last_event": max(stamps) if stamps else None,
    "user_turns": user_turns,
    "tokens": dict(tok),
    "cache_hit_rate": cache_hit_rate,
    "models": {m: dict(c) for m, c in per_model.items()},
    "tool_calls": dict(tools.most_common()),
    "tool_errors": dict(tool_fail),
    "refusals": dict(refusals),
    "transcript": tpath,
}

# Concurrent sessions end concurrently. Take the lock (same discipline as
# qa_log.py) or drop the line — never interleave a half-written record.
try:
    os.makedirs(os.path.dirname(ledger), exist_ok=True)
    with open(ledger, "a", encoding="utf-8") as fh:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
except Exception:
    pass
PY
)

printf '%s' "$input" | python3 -c "$SCRIPT" "$LEDGER" 2>/dev/null

exit 0
