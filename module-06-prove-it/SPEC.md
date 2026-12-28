# Spec: rules that must always hold

The functions are `split_bill` and `settle_up`, from modules 1 and 2. These rules hold for every valid input, not only the examples.

## Splitting a bill
- **R1** The shares add up to exactly the total.
- **R2** Leftover cents go to the first people in the list, one each. So no two shares differ by more than 1 cent.
- **R3** A total of 0 is allowed, and everyone gets 0.

## Settling up
- **R4** After all the payments, every balance is 0.
- **R5** At each step, whoever owes most pays whoever is owed most. Ties go in alphabetical order.
- **R6** The balances that were passed in are not changed.

## Out of scope
How fast it is. How the code is written.
