#!/bin/bash
# PreToolUse(Bash) guard — mechanical enforcement of two failure classes that
# recur because they depend on remembering a rule at exactly the wrong moment,
# late in a long session. Advice did not hold; a hook does.
#
# Installed 2026-08-03 with David's explicit approval, after both fired in one
# session (a private application repo, during a build-tool migration + payments-SDK major bump):
#
#   1. `git reset --hard origin/main` was run to sync main while an unrelated,
#      verified-but-uncommitted fix sat in the working tree. The reset ate it
#      silently. The rule already existed (lessons L-002 / L-013) and was still
#      not applied in the moment.
#   2. A ~40-minute eval run was piped through `| tail -40`, which buffers until
#      exit. That destroyed all incremental progress output, and the resulting
#      blindness was then read as evidence the job had stalled -- so a healthy
#      run was killed. The harness had been printing per-case progress with
#      flush=True the whole time.
#
# Check 1 DENIES (it destroys work). Check 2 only WARNS (it is a judgement call,
# and there are legitimate uses of tail).
#
# Fails open by design: any missing dependency, unparseable input, or non-repo
# directory exits 0. A guard that blocks work when it is confused is worse than
# no guard -- and this file is itself an instance of the class it protects
# against, so it must never be the thing that wedges a session.

set -u

input=$(cat 2>/dev/null) || exit 0
[ -n "$input" ] || exit 0
command -v jq >/dev/null 2>&1 || exit 0

cmd=$(jq -r '.tool_input.command // ""' <<<"$input" 2>/dev/null) || exit 0
bg=$(jq -r '.tool_input.run_in_background // false' <<<"$input" 2>/dev/null) || bg=false
hook_cwd=$(jq -r '.cwd // ""' <<<"$input" 2>/dev/null) || hook_cwd=""
[ -n "$cmd" ] || exit 0

deny() {
  jq -n --arg r "$1" '{
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      permissionDecision: "deny",
      permissionDecisionReason: $r
    }
  }'
  exit 0
}

note() {
  jq -n --arg c "$1" '{
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      additionalContext: $c
    }
  }'
  exit 0
}

# Explicit override: the operator really does mean to discard work.
case "$cmd" in
  *CLAUDE_ALLOW_DESTRUCTIVE=1*) exit 0 ;;
esac

# ── 1. Destructive git ops against a dirty tree ───────────────────────────────
#
# Matched narrowly. `git reset --soft/--mixed` are NOT matched: they keep the
# working tree. `git checkout <branch>` is NOT matched -- only the
# `checkout -- <path>` / `checkout .` pathspec form, which overwrites files.
#
# Match against a NORMALIZED command with `git -C <path>` collapsed back to
# plain `git`. Without this the substring patterns below silently miss the
# `-C` form entirely: "git -C /repo reset --hard" does not contain the
# contiguous string "git reset --hard". That was a second, deeper layer of the
# same hole -- fixing target resolution alone was not enough, because detection
# never fired in the first place.
norm=$(sed 's/git[[:space:]]\{1,\}-C[[:space:]]\{1,\}[^[:space:]]\{1,\}/git/g' <<<"$cmd")

is_destructive=""
case "$norm" in
  *"git reset --hard"*|*"git reset "*" --hard"*) is_destructive="reset --hard" ;;
  *"git checkout -- "*)                          is_destructive="checkout -- <path>" ;;
  *"git checkout ."*)                            is_destructive="checkout ." ;;
  *"git clean -"*[fF]*)                          is_destructive="clean -f" ;;
  *"git stash pop"*)                             is_destructive="stash pop" ;;
  *"git stash drop"*)                            is_destructive="stash drop" ;;
esac

if [ -n "$is_destructive" ]; then
  # Resolve the directory the command will actually operate on. Three sources,
  # in increasing precedence: the hook's cwd, a leading `cd <path> &&`
  # (lesson L-003), and `git -C <path>` which overrides both.
  #
  # The `-C` form was a REAL HOLE found by running the guard against a live
  # command rather than trusting the unit cases: `git -C /repo reset --hard`
  # from a non-repo cwd sailed straight through, and that is a form used
  # constantly. The unit tests all passed; the actual invocation did not.
  target="$hook_cwd"

  lead=$(sed -n 's/^[[:space:]]*cd[[:space:]]\{1,\}\([^&;|]*\).*/\1/p' <<<"$cmd" | head -1)
  lead=$(sed 's/[[:space:]]*$//; s/^"//; s/"$//; s/^'"'"'//; s/'"'"'$//' <<<"$lead")
  if [ -n "$lead" ]; then
    case "$lead" in
      /*) [ -d "$lead" ] && target="$lead" ;;
      *)  [ -d "$hook_cwd/$lead" ] && target="$hook_cwd/$lead" ;;
    esac
  fi

  dashc=$(sed -n 's/.*git[[:space:]]\{1,\}-C[[:space:]]\{1,\}\([^[:space:]]*\).*/\1/p' <<<"$cmd" | head -1)
  dashc=$(sed 's/^"//; s/"$//; s/^'"'"'//; s/'"'"'$//' <<<"$dashc")
  if [ -n "$dashc" ]; then
    case "$dashc" in
      /*) [ -d "$dashc" ] && target="$dashc" ;;
      *)  [ -d "$hook_cwd/$dashc" ] && target="$hook_cwd/$dashc" ;;
    esac
  fi
  [ -n "$target" ] && [ -d "$target" ] || exit 0

  git -C "$target" rev-parse --git-dir >/dev/null 2>&1 || exit 0

  case "$is_destructive" in
    "stash pop"|"stash drop")
      # L-021: the stash list is shared across ALL worktrees of a repo. Popping
      # assumes your entry is on top, which is a race with every other session.
      count=$(git -C "$target" stash list 2>/dev/null | wc -l | tr -d ' ')
      [ "${count:-0}" -gt 0 ] || exit 0
      deny "BLOCKED: \`git $is_destructive\` in $target — the stash list is SHARED across all worktrees of this repo (lesson L-021), and there are $count entries. You cannot assume the top entry is yours.

Inspect first:   git -C \"$target\" stash list
Apply a SPECIFIC entry:  git -C \"$target\" stash apply stash@{N}   (apply, not pop — keeps it on failure)

Override, if you are certain: prefix the command with CLAUDE_ALLOW_DESTRUCTIVE=1"
      ;;
    "clean -f")
      untracked=$(git -C "$target" status --porcelain 2>/dev/null | grep -c '^??')
      [ "${untracked:-0}" -gt 0 ] || exit 0
      deny "BLOCKED: \`git clean\` in $target would permanently delete $untracked untracked file(s) — including any that another session or process created (lesson L-013).

Look at what would go:  git -C \"$target\" clean -nd

Override, if you are certain: prefix the command with CLAUDE_ALLOW_DESTRUCTIVE=1"
      ;;
    *)
      # Tracked modifications only: untracked files survive reset --hard and a
      # pathspec checkout, so counting them here would be a false positive.
      dirty=$(git -C "$target" status --porcelain --untracked-files=no 2>/dev/null)
      [ -n "$dirty" ] || exit 0
      n=$(wc -l <<<"$dirty" | tr -d ' ')
      files=$(cut -c4- <<<"$dirty" | head -8 | sed 's/^/    /')
      more=""
      [ "$n" -gt 8 ] && more="
    ... and $((n - 8)) more"
      deny "BLOCKED: \`git $is_destructive\` in $target would DESTROY uncommitted changes to $n tracked file(s):

$files$more

This is exactly how a verified-but-uncommitted fix was lost on 2026-08-03 (lessons L-002 / L-013). Work you have not committed is not safe from a sync.

Commit it:   git -C \"$target\" add <paths> && git -C \"$target\" commit -m '...'
Or park it:  git -C \"$target\" stash push -m 'describe it' -- <paths>
Or see it:   git -C \"$target\" diff

Override, if the changes really are disposable: prefix the command with CLAUDE_ALLOW_DESTRUCTIVE=1"
      ;;
  esac
fi

# ── 2. Backgrounded job piped into a buffering filter ─────────────────────────
#
# `tail`/`head`/`sort`/`wc` emit nothing until stdin closes, so a long job piped
# through one produces ZERO output until it exits. That is not merely
# inconvenient: it removes the only evidence that would distinguish "working
# slowly" from "stalled", which is how a healthy 40-minute run got killed.
if [ "$bg" = "true" ]; then
  case "$cmd" in
    *"|"*tail*|*"|"*head*|*"| sort"*|*"| wc"*)
      case "$cmd" in
        *">"*.log*|*"tee "*) : ;;  # already persisting output somewhere readable
        *)
          note "Heads-up (non-blocking): this backgrounded command pipes into a buffering filter (tail/head/sort/wc). Those emit NOTHING until the job exits, so you will have no progress signal while it runs — and no way to tell 'slow' from 'stalled'.

On 2026-08-03 that led to a healthy ~40-minute eval run being killed; it had been printing per-case progress with flush=True all along, into a tail that swallowed it.

Prefer:  <cmd> > /tmp/<name>.log 2>&1     then read the file incrementally
Python:  add -u (unbuffered) for live output."
          ;;
      esac
      ;;
  esac
fi

exit 0
