#!/usr/bin/env python3
"""Append JSON entries to the QA ledger under an exclusive lock (cross-process safe).

Concurrent Claude sessions all write ~/.claude/qa-ledger.jsonl; this serializes
their appends and rejects malformed input so the file can't be corrupted.

Usage:
  python3 qa_log.py '<json object>'          # one entry as an argument
  printf '%s\n' '<json>' '<json>' | qa_log.py  # one or many entries via stdin

Validates every line is a JSON object; if ANY line is malformed it refuses the
whole batch (all-or-nothing). Override the target with QA_LEDGER=/path.
"""
import fcntl
import json
import os
import sys

LEDGER = os.environ.get("QA_LEDGER", os.path.expanduser("~/.claude/qa-ledger.jsonl"))


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else sys.stdin.read()
    raw_lines = [ln.strip() for ln in src.splitlines() if ln.strip()]
    if not raw_lines:
        sys.exit("qa_log: nothing to append")

    normalized = []
    for i, ln in enumerate(raw_lines, 1):
        try:
            obj = json.loads(ln)
        except Exception as e:
            sys.exit(f"qa_log: line {i} is invalid JSON — refusing the whole batch: {e}")
        if not isinstance(obj, dict):
            sys.exit(f"qa_log: line {i} is not a JSON object — refusing")
        normalized.append(json.dumps(obj, ensure_ascii=False))

    # Exclusive advisory lock serializes appends across processes (macOS + Linux).
    with open(LEDGER, "a", encoding="utf-8") as f:
        fcntl.flock(f.fileno(), fcntl.LOCK_EX)
        try:
            for line in normalized:
                f.write(line + "\n")
            f.flush()
            os.fsync(f.fileno())
        finally:
            fcntl.flock(f.fileno(), fcntl.LOCK_UN)

    n = len(normalized)
    print(f"qa_log: appended {n} entr{'y' if n == 1 else 'ies'} to {LEDGER}")


if __name__ == "__main__":
    main()
