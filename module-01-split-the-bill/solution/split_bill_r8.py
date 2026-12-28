def split_bill(total_cents: int, people: list[str], first: int = 0) -> dict[str, int]:
    if type(total_cents) is not int:                      # R1
        raise TypeError("total_cents must be an int")
    if not people:                                        # R5
        raise ValueError("at least one person is needed")
    if total_cents < 0:                                   # R6
        raise ValueError("total_cents cannot be negative")
    if len(set(people)) != len(people):                   # R7
        raise ValueError("names must be unique")

    n = len(people)
    base, leftover = divmod(total_cents, n)               # R2, R3
    return {name: base + (1 if (i - first) % n < leftover else 0)   # R4, R8
            for i, name in enumerate(people)}
