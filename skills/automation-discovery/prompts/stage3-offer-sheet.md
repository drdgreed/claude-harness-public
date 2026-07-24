# Stage 3 — Offer sheet (orchestrator, then user gate)

Run this yourself. Input is the database only — if you find yourself wanting to re-read raw history, stop; the corpus is either sufficient or Stage 1/2 needs another pass.

Before drafting anything, cross-check every audited candidate against the `existing-automation` audit notes from Stage 0. A candidate whose job matches one of those notes is `overlap = exact` — it is not offerable, no matter how strong its event count looks.

For each `candidates` row with status `audited` and no unresolved `block` note, decide whether a buildable tool exists that is worth offering. Write 2–5 `offers` rows total (fewer is fine; zero means deliver the too-thin report):

- `title` — plain name, no branding.
- `what_it_does` — 2–4 sentences: the job it performs, on what input, producing what output. Smallest complete version, not the dream version.
- `evidence_query` — a SQL query against this database that shows the supporting events. The user must be able to run it and see their own history justify the offer.
- `run_cost` — honest: setup time, what it needs connected, ongoing attention, any money.
- `receipt_contract` — the specific proofs that will exist if this is built, chosen for THIS tool. Name each one as an executable claim (e.g. "run on the real backlog export from <date>, output includes items X-style", "same input twice → second run reports duplicate and changes nothing", "STOP file present → refuses before reading input"). Three to five items. This contract is what Stage 4 will be held to — write only receipts you can actually demonstrate.

Then present the sheet to the user as short prose, one paragraph per offer: what it does, one line of evidence in their own words ("you did this 7 times in June across 4 tickets — run the query to see"), the cost, what proof they'll get, and the offer's overlap status. End the sheet with one direct question: "Is any of this already automated — by you or a teammate, including automations running under someone's personal account?" The corpus cannot see those, and the user's answer is the only reliable overlap check. No recommendation pressure; ranking by evidence strength is fine, overselling is not.

GATE: the user picks one offer, asks for changes, or declines all. Record the outcome in `offers.status` (`chosen` / `declined`). Declining everything is a legitimate ending — the corpus remains theirs and this run still produced a true map of their recurring work.
