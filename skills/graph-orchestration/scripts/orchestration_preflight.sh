#!/bin/bash
# orchestration_preflight.sh — deterministic loop-readiness gate for specs.
# Usage: orchestration_preflight.sh <spec.md>
# Exit 0 = pass ("PREFLIGHT PASS: <path>"); exit 1 = fail ("PREFLIGHT FAIL: <reason>").
# Policy: unattended runners run this before cycle 1. A missing or unreadable
# script/spec is a FAIL (stop), never a skip.
# BSD userland only. Checks are intentionally dumb (grep-level): Mermaid validity,
# schema correctness, and table completeness are spec-review judgment calls, not gates.
# Fence-aware: lines inside ``` or ~~~ fenced code blocks are ignored for both
# header detection and section-boundary detection — a fenced template example
# containing a literal '## Orchestration' or '## Testing' line must not fool the gate.

set -u

fail() { printf 'PREFLIGHT FAIL: %s\n' "$1"; exit 1; }

[ "$#" -eq 1 ] || fail "usage: orchestration_preflight.sh <spec.md>"
spec="$1"
[ -f "$spec" ] && [ -r "$spec" ] || fail "spec not readable: $spec"

# Fence tracking is length-and-char aware, not a naive toggle: a fence only closes
# on a line whose backtick/tilde run matches the SAME character and is AT LEAST as
# long as the run that opened it (CommonMark nesting rule). A naive "any ``` or ~~~
# toggles" flag breaks on a wider outer fence (e.g. `````) wrapping narrower nested
# fences (```` / ```) — the nested runs would falsely close the outer fence and
# expose its contents as unfenced.

# Header check: exact match on '## Orchestration' (no trailing words like "Notes"),
# fenced lines ignored so a fenced example can't fake the header.
awk '
  {
    m = match($0, /^(```+|~~~+)/)
    len = m ? RLENGTH : 0
    ch  = m ? substr($0, 1, 1) : ""
  }
  fence {
    if (len >= flen && ch == fchar) fence = 0
    next
  }
  len >= 3 { fence = 1; flen = len; fchar = ch; next }
  /^## Orchestration[[:space:]]*$/ { found = 1 }
  END { exit !found }
' "$spec" || fail "missing '## Orchestration' header: $spec"

# Section body: lines after the header, up to the next unfenced '## ' header or EOF.
# Fenced lines are printed as section content once inside the section, but never
# trigger the header-start or header-end match.
section=$(awk '
  {
    m = match($0, /^(```+|~~~+)/)
    len = m ? RLENGTH : 0
    ch  = m ? substr($0, 1, 1) : ""
  }
  fence {
    if (len >= flen && ch == fchar) fence = 0
    if (f) print
    next
  }
  len >= 3 { fence = 1; flen = len; fchar = ch; if (f) print; next }
  !f && /^## Orchestration[[:space:]]*$/ { f = 1; next }
  f && /^## / { exit }
  f { print }
' "$spec")

printf '%s\n' "$section" | grep -q '[^[:space:]]' \
  || fail "'## Orchestration' section is empty: $spec"

printf '%s\n' "$section" \
  | grep -qwiE 'sequential|router|parallel|orchestrator|review loop|evaluator|diamond' \
  || fail "no pattern named in Orchestration section: $spec"

if printf '%s\n' "$section" | grep -qwiE 'parallel|diamond'; then
  printf '%s\n' "$section" | grep -qiE 'worktree|read-only' \
    || fail "parallel/diamond declared but no isolation ('worktree' or 'read-only'): $spec"
fi

printf 'PREFLIGHT PASS: %s\n' "$spec"
exit 0
