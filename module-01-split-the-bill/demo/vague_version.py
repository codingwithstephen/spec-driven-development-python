"""One plausible answer to the vague prompt. It looks right, and it even has a passing test."""


def split_bill(total, people):
    share = round(total / len(people), 2)
    return {person: share for person in people}
