# Spec: settle up

## Goal
Turn a group's balances into a short list of payments that clears every debt.

## Interface
`settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]`

Each payment is `(from, to, cents)`, in the order it is made.

## Requirements
- **R1** Balances are whole cents. Anything that is not an `int` raises `TypeError`. A negative balance means the person owes money.
- **R2** Balances that do not add up to 0 raise `ValueError`.
- **R3** After all payments, every balance is 0.
- **R4** Every payment is more than 0. People who owe money only pay, and people who are owed money only receive.
- **R5** At each step, whoever owes most pays whoever is owed most, as much as both balances allow.
- **R6** Ties are broken by name, in alphabetical order.
- **R7** A group of n people never needs more than n - 1 payments.
- **R8** If nobody owes anything, the result is an empty list.

## Example
| Step | Ana | Ben | Cy | Payment |
|---|---|---|---|---|
| Start | -500 | -300 | 800 | |
| 1 | 0 | -300 | 300 | Ana pays Cy 500 |
| 2 | 0 | 0 | 0 | Ben pays Cy 300 |

## Out of scope
Proving that the number of payments is the smallest possible. Currencies, partial payments, saving anything.
