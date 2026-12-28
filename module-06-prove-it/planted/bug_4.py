"""SplitIt, with one bug planted in it. Don't read it yet: catch it with a test."""


def split_bill(total_cents: int, people: list[str]) -> dict[str, int]:
    if type(total_cents) is not int:
        raise TypeError("total_cents must be an int")
    if not people:
        raise ValueError("at least one person is needed")
    if total_cents < 0:
        raise ValueError("total_cents cannot be negative")
    if len(set(people)) != len(people):
        raise ValueError("names must be unique")
    base, leftover = divmod(total_cents, len(people))
    return {name: base + (1 if i < leftover else 0) for i, name in enumerate(people)}


def settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]:
    if any(type(cents) is not int for cents in balances.values()):
        raise TypeError("balances must be whole cents")
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to 0")
    left = {name: balances[name] for name in sorted(balances)}
    payments = []
    while any(abs(cents) > 1 for cents in left.values()):
        payer = min(left, key=left.get)
        payee = max(left, key=left.get)
        cents = min(-left[payer], left[payee])
        left[payer] += cents
        left[payee] -= cents
        payments.append((payer, payee, cents))
    return payments
