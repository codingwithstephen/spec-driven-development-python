# Spec: split a bill

## Goal
Split a bill between friends so the shares always add up to the total, to the cent.

## Interface
`split_bill(total_cents: int, people: list[str]) -> dict[str, int]`

## Requirements
- **R1** Money is whole cents. A total that is not an `int` raises `TypeError`.
- **R2** The shares add up to exactly `total_cents`.
- **R3** No two shares differ by more than 1 cent.
- **R4** Leftover cents go to the first people in the list, one each.
- **R5** An empty list of people raises `ValueError`.
- **R6** A negative total raises `ValueError`. A total of 0 is allowed.
- **R7** Duplicate names raise `ValueError`.

## Examples
| total_cents | people | result |
|---|---|---|
| 9000 | Ana, Ben, Cy | 3000, 3000, 3000 |
| 10000 | Ana, Ben, Cy | 3334, 3333, 3333 |
| 2 | Ana, Ben, Cy | 1, 1, 0 |

## Out of scope
Currencies, tips, tax, unequal shares, saving anything.
