#!/bin/bash
# StopFailure hook — record turns that died on an API-level error.
#
# WHY
# ---
# your operating reference and the playbook both carry the same warning: **rate-limited
# firings are skipped, not retried** — "a nightly loop that hits limits silently
# doesn't run; check the run records, don't assume." The problem is that no run
# record distinguished the three cases that look identical from outside:
#
#   * the loop ran and had nothing to do
#   * the loop never fired (launchd/cron)
#   * the loop fired and the API turned it away (rate limit, billing, overload)
#
# The trust ledger already learned this lesson the expensive way: it counted
# quiet nights and a crashed grader as FAILures, drove a healthy category to a
# 0.20 pass rate, and demoted it. The fix there was four verdicts instead of two.
# This is the same fix at the transport layer — an API refusal is INFRASTRUCTURE,
# not work quality, and it needs its own timestamped record or it gets
# misattributed to whatever ran that night.
#
# StopFailure cannot block (the turn is already over). This is pure telemetry.
# Fails open.

set -u

LEDGER="${HARNESS_FAILURE_LEDGER:-$HOME/.claude/harness-failures.jsonl}"

input=$(cat 2>/dev/null) || exit 0
[ -n "$input" ] || exit 0
command -v python3 >/dev/null 2>&1 || exit 0

SCRIPT=$(cat <<'PY'
import json, os, sys, fcntl, datetime

ledger = sys.argv[1]
try:
    h = json.load(sys.stdin)
except Exception:
    sys.exit(0)

rec = {
    "at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
    "role": os.environ.get("HARNESS_AGENT_ROLE", "interactive"),
    "session_id": h.get("session_id"),
    "cwd": h.get("cwd"),
    # rate_limit | overloaded | authentication_failed | billing_error |
    # max_output_tokens | ... — the discriminator that was missing.
    "error_type": h.get("error_type"),
    "error_message": (h.get("error_message") or "")[:400],
    "agent_type": h.get("agent_type"),
}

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
