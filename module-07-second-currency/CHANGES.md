# What changes, and where

| Old rule | New rule | Lives in |
|---|---|---|
| Money is cents | The smallest unit of its currency (R2) | parse, format, column names |
| Money has 2 decimals | It depends on the currency (R3) | parse, format |
| A group's balances add up to 0 | They do in each currency (R4) | balances |
| Settle a group | Settle a group in one currency (R5) | settle |
| The file has no currency | Old rows are EUR (R6) | a new migration |

## Order
1. Spec. 2. Tests. 3. Code. 4. Look for what the old rules left behind.

## Retired words
If one of these is still in the code, an old rule may be hiding there: `cents`, `100`, `.2f`, `:02`
