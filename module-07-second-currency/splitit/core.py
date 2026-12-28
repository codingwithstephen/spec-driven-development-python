"""Split a bill (module 1) and settle up (module 2)."""


def split_bill(total: int, people: list[str]) -> dict[str, int]:
    if type(total) is not int:
        raise TypeError("total must be an int")
    if not people:
        raise ValueError("at least one person is needed")
    if total < 0:
        raise ValueError("total cannot be negative")
    if len(set(people)) != len(people):
        raise ValueError("names must be unique")
    base, leftover = divmod(total, len(people))
    return {name: base + (1 if i < leftover else 0) for i, name in enumerate(people)}


def settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]:
    if any(type(amount) is not int for amount in balances.values()):
        raise TypeError("balances must be whole numbers")
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to 0")
    left = {name: balances[name] for name in sorted(balances)}
    payments = []
    while any(left.values()):
        payer = min(left, key=left.get)
        payee = max(left, key=left.get)
        amount = min(-left[payer], left[payee])
        left[payer] += amount
        left[payee] -= amount
        payments.append((payer, payee, amount))
    return payments
