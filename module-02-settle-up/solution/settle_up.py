def settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]:
    if any(type(cents) is not int for cents in balances.values()):   # R1
        raise TypeError("balances must be whole cents")
    if sum(balances.values()) != 0:                                  # R2
        raise ValueError("balances must add up to 0")

    left = {name: balances[name] for name in sorted(balances)}       # R6
    payments = []
    while any(left.values()):                                        # R3, R8
        payer = min(left, key=left.get)                              # R5
        payee = max(left, key=left.get)
        cents = min(-left[payer], left[payee])                       # R4
        left[payer] += cents
        left[payee] -= cents
        payments.append((payer, payee, cents))
    return payments
