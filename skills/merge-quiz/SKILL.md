---
name: merge-quiz
description: Inverted code review for high-stakes merges — generate an HTML report explaining a change (context, intuition, what actually changed) ending in a quiz the user must pass before the change merges. Use when the user says "quiz me", "merge quiz", or "quiz me before merge"; OFFER it (don't force it) when a diff touching auth, billing, data-loss surfaces, or the production deploy path is about to merge.
---

# Merge Quiz — prove understanding before merging

Reading a diff produces superficial understanding. When the model wrote more code in an
hour than you'd write in a week, the reviewer becomes the student: you don't merge until
you can answer for the change.

## Procedure

1. **Build the report** as ONE self-contained HTML file (inline CSS/JS, no external
   requests) in the scratchpad, and send it with SendUserFile (display: render):
   - **Context** — why this change exists; what breaks without it.
   - **Intuition** — the mental model: how the solution works, in prose + a diagram if the
     data flow is non-obvious.
   - **What actually changed** — file-by-file, honest about anything mechanical vs judgment.
   - **The quiz** — ~5 questions targeting the RISKIEST parts of the diff (the parts where
     a wrong understanding costs money/auth/data), not trivia. Multiple choice with one
     defensibly-correct answer each; answers revealed client-side after selection.
2. **Grade honestly.** You report your answers; score them. Missed questions get an
   explanation AND a follow-up question on the same area — re-quiz until clean.
3. **Gate the merge.** The change is not merged until the quiz is passed. If the user
   overrides ("merge anyway"), record the override in the session receipts — the user's call,
   but on the record.

## Rules

- Quiz the diff that will MERGE, not the story of it: questions must be answerable only by
  someone who understands this change (not generic trivia about the stack).
- Wrong answers are information: 2+ misses = the report's explanation failed — rewrite the
  Intuition section, don't just re-ask.
- This skill gates; it does not merge. Merging stays a human action (or an explicitly
  approved command after the pass).
