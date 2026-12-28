from functools import lru_cache


def _follow_the_rule(balances: dict[str, int]) -> list[tuple[str, str, int]]:
    left = {name: balances[name] for name in sorted(balances)}
    payments = []
    while any(left.values()):
        payer = min(left, key=left.get)
        payee = max(left, key=left.get)
        cents = min(-left[payer], left[payee])
        left[payer] += cents
        left[payee] -= cents
        payments.append((payer, payee, cents))
    return payments


def _split_into_groups(balances: dict[str, int]) -> list[dict[str, int]]:
    """Split people into as many groups as possible whose balances each add up to 0."""
    names = sorted(name for name, cents in balances.items() if cents)
    everyone = (1 << len(names)) - 1

    @lru_cache(None)
    def best(used: int, total: int) -> tuple[int, tuple[int, ...]]:
        if used == everyone:
            return 0, ()
        options = []
        for i, name in enumerate(names):
            if not used >> i & 1:
                new_total = total + balances[name]
                groups, order = best(used | 1 << i, new_total)
                options.append((groups + (new_total == 0), (i,) + order))
        return max(options, key=lambda option: option[0])

    groups, current = [], {}
    for i in best(0, 0)[1]:
        current[names[i]] = balances[names[i]]
        if sum(current.values()) == 0:
            groups.append(current)
            current = {}
    return groups


def settle_up(balances: dict[str, int], fewest: bool = False) -> list[tuple[str, str, int]]:
    if any(type(cents) is not int for cents in balances.values()):   # R1
        raise TypeError("balances must be whole cents")
    if sum(balances.values()) != 0:                                  # R2
        raise ValueError("balances must add up to 0")
    if not fewest:
        return _follow_the_rule(balances)
    if sum(1 for cents in balances.values() if cents) > 12:          # R9
        raise ValueError("fewest=True supports up to 12 people with a balance")
    # n people in g groups that each add up to 0 need n - g payments.
    return [payment for group in _split_into_groups(balances) for payment in _follow_the_rule(group)]
