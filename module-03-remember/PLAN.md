# Plan: remember groups and expenses

## Data model
| Table | Holds | Why |
|---|---|---|
| groups | id, name | R1 |
| members | group, name | R1 |
| expenses | id, group, payer, description, total | R3 |
| shares | expense, group, member, cents | R4, R5, R7, R8 |

## Decisions
- **D1 Save each share.** Instead of splitting again when we read. If the split rule changes, old bills must not (R4).
- **D2 Work out balances.** Instead of saving them. One fact in one place can't disagree with itself (R5, R7).
- **D3 Use sqlite3, which comes with Python.** Instead of an ORM. Four tables don't need one.
- **D4 Turn foreign keys on in open_store.** SQLite normally leaves them off for each new connection (R7, R8).
- **D5 Save an expense in one transaction.** All of it is saved, or none (R6).

## When to think again
- D2: if adding up balances gets slow. Measure first.
- D3: if several people need to write at the same time.
