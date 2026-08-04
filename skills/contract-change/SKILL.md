---
name: contract-change
description: "Enumerate the blast radius before changing anything other code depends on — a function signature, API response shape, DB column, event payload, config key, or exported type. Use when the user says \"blast radius\", \"who calls this\", \"breaking change\", \"change the signature\", \"rename\", \"what depends on this\", or BEFORE editing any symbol or shape that crosses a file, process, or repo boundary."
---

# Contract Change — find every observer before you move the thing they observe

This is lesson **L-005** turned into a step. The rule ("grep broadly when changing
a function's contract, not just the file you're editing") kept being remembered
*after* the breakage. L-034 already established the general principle: *when a
lesson recurs after being written, the lesson was the wrong artifact.* So this is
a procedure with an artifact, not a reminder.

**The core asymmetry:** a contract change breaks things *where you are not
looking*. You edit `a.py`, its tests pass, and the failure is in `b.py`, a
template, a cached JSON shape, or a frontend the compiler never sees.

## Step 1 — Name the contract

One line: *what shape is changing, from what, to what.* Signature, response body,
column type, event schema, config key, exported type, CLI flag, env var.

If the user cannot write that line, you do not yet know what you are changing.

## Step 2 — Sweep all five observer classes

Direct callers are the easy 20%. The other four are where the outages live.

| # | Class | How to find it | Why grep-the-symbol misses it |
|---|---|---|---|
| 1 | **Direct callers** | `git grep -n "<symbol>"` | — |
| 2 | **Dynamic / indirect** | `git grep -nE "['\"]<symbol>['\"]"` | `getattr`, `getattr`-style dispatch, DI containers, route tables, decorators, serializer field lists, template variables — the name appears as a *string*, not an identifier |
| 3 | **Serialized contracts** | grep the *field name*; check migrations, cache keys, queue payloads | These cross a process boundary. No compiler, no type checker, no import graph sees them. A cached value written by old code is read by new code. |
| 4 | **Out-of-repo consumers** | frontend fetches, other services, webhooks, saved queries, dashboards, published SDKs | Not in this repo at all. The import graph is structurally incapable of showing them. |
| 5 | **Tests asserting the OLD shape** | run the full suite, not the file's tests | A failure here is **information**: it means you changed a real contract. `~/CLAUDE.md` Hard Limits: *never weaken, skip, or delete an existing test to get to green.* |

Baseline commands:

```bash
git grep -n "<symbol>"                       # 1
git grep -nE "['\"]<symbol>['\"]"            # 2 — dynamic dispatch, string refs
git grep -n "<field_name>"                   # 3 — serialized shapes
git log -S "<symbol>" --oneline | head       # when it appeared, who else touched it
```

`git log -S` matters: it surfaces the commits that *introduced or removed* the
symbol, which usually names the subsystems that care about it — including ones
whose current code no longer mentions it by that name.

## Step 3 — Write the artifact

The enumeration goes in `implementation-notes.md` **before the edit**
(your operating reference already mandates that file for deviations). An in-head list
is not checkable, and cannot be reviewed:

```markdown
## Blast radius — <contract>, <old> → <new>
| Observer | Location | Class | Disposition |
|---|---|:-:|---|
| billing.charge() | src/billing.py:142 | 1 | updated |
| "amount_cents" in webhook payload | src/webhooks/stripe.py:88 | 3 | UNCHANGED — external contract, kept |
| frontend useInvoice() | (other repo) | 4 | ACCEPTED BREAK — needs PR in web repo first |
| test_invoice_totals | tests/test_billing.py:61 | 5 | asserts old shape → updated with the fix |
```

Every row ends in exactly one of: **verified unaffected · updated · accepted
break (with the follow-up named)**. A row with no disposition is unfinished work.

## Step 4 — Prefer expand/contract over a hard swap

If class 3 or 4 has any rows, do not swap in one step. Add the new shape, support
both, migrate consumers, then remove the old one — same discipline as
`migration-safety`, for the same reason: **a rollback puts old code back against
new data.**

## Step 5 — Convert to a standing goal if it bit you

If this contract has broken before, the covering test becomes a `goals/*.md`
invariant re-verified daily, forever (`your ops playbook` Layer 5, Rule 6). A
contract that broke once is the highest-yield candidate there is: it is proven
falsifiable, and the predicate already exists.

## Rules

- Cite real locations you actually read. Inference is labeled `inference`.
- "The type checker would catch it" is true only for classes 1 and 2 — and only
  in typed code with no dynamic dispatch. It is never true for 3 or 4.
- A green suite proves the observers **you have tests for** still work. Classes 3
  and 4 usually have none; that absence is the finding.
- This is a READ + ENUMERATE step. It ends in a table, not an edit.
