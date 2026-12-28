# Spec: the command line

## Goal
Use SplitIt from a terminal: make a group, add expenses, and see who pays whom.

## Requirements
- **R1** `new NAME MEMBER...` makes a group and prints its number.
- **R2** Amounts are typed like `19.99` and kept as exact cents. More than 2 decimals is a mistake.
- **R3** `add GROUP DESCRIPTION AMOUNT PAYER [--for NAME...]` saves an expense. `list GROUP` shows them all.
- **R4** `balances GROUP` shows every member's balance, with 2 decimals.
- **R5** `settle GROUP` shows who pays whom, or says that everyone is settled up.
- **R6** A mistake prints one line that starts with `error:`, saves nothing, and exits with code 2.
- **R7** `--file PATH` chooses the data file. Without it, the file is `splitit.db`.
- **R8** `remove GROUP EXPENSE` deletes an expense. A number that isn't in the group is a mistake.

## Example
```
new Trip Ana Ben Cy        Group 1: Trip
add 1 Dinner 90.00 Ana     Expense 1: Dinner 90.00
settle 1                   Ben pays Ana 30.00
                           Cy pays Ana 30.00
```

## Out of scope
Exporting, colours, editing an expense, prompts that ask questions.
