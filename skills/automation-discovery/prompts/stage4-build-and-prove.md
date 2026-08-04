# Stage 4 — Build and prove the chosen offer

Input: the single `offers` row with status `chosen`. Everything you build lives inside the user's write root. Nothing outside it is written, sent, posted, or deployed unless the user explicitly authorizes that named action and destination.

## Build

Build the smallest complete version of exactly `what_it_does` — resist scope growth, including the user's own mid-build "while you're in there" asks (note them for a future offer instead). Whatever the form (script, watcher, skill, small app), it must:

1. perform the job on a real input, not describe it;
2. accept a new input without code edits;
3. fail safely on bad input, before partial effects;
4. have one exact rerun command, written down.

Prefer deterministic code for validation, state, dedupe, and stop controls; use AI inside the tool only where the job genuinely needs semantic judgment, and make that visible in its output.

## Prove

Execute every item in the offer's `receipt_contract`, exactly as written at offer time. For each item insert a `receipts` row: `kind` (the contract item), `command` (what you actually ran), `output_excerpt` (pasted, unedited; truncate long output and say so), `created_at`. The contract is the whole test — no substitutions, no extra theater. If an item cannot be demonstrated, the receipt row says FAILED or UNTESTED with the reason; do not quietly rewrite the contract.

## Deliver

Tell the user in prose: where the tool lives, the rerun command, which receipts passed, which didn't and why, and what remains untested. Update `offers.status` to `built`. The corpus, the offer sheet, the tool, and the receipts are now all durable artifacts in their write root — a fresh agent could pick any of them up without this conversation.
