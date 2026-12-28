# Spec: remember groups and expenses

## Goal
SplitIt remembers each group and its expenses, so balances are right every time you open it.

## Interface
- `open_store(path) -> sqlite3.Connection`
- `create_group(db, name, members) -> int`
- `add_expense(db, group_id, description, total_cents, paid_by, shared_by=None) -> int`
- `expenses(db, group_id) -> list[tuple[int, str, int, str]]`
- `delete_expense(db, expense_id)`
- `balances(db, group_id) -> dict[str, int]`

## Requirements
- **R1** A group has a name and at least one member. Names are unique in a group, or `ValueError`.
- **R2** Everything is still there after the app closes and opens again.
- **R3** An expense has a description, a total in whole cents above 0, and a payer from the group.
- **R4** An expense is split by `split_bill` between some or all members. Saved shares never change.
- **R5** A balance is what someone paid minus their shares. A group's balances add up to 0.
- **R6** An expense is saved completely, or not at all.
- **R7** Deleting an expense removes its shares, and the balances follow.
- **R8** The database refuses a share for someone who is not in the group.

## Example
Ana, Ben and Cy. Ana pays 9000 for dinner, shared by all. Ben pays 3000 for a taxi, shared by Ben and Cy.

| | Ana | Ben | Cy |
|---|---|---|---|
| Paid | 9000 | 3000 | 0 |
| Shares | 3000 | 4500 | 4500 |
| Balance | 6000 | -1500 | -4500 |

Delete the taxi, and the balances are 6000, -3000, -3000.

## Out of scope
Logins, currencies, categories, editing an expense, sharing data between devices.
