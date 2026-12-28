from vague_version import split_bill

shares = split_bill(100, ["Ana", "Ben", "Cy"])
print(shares)
print("bill: 100.00   collected:", round(sum(shares.values()), 2))
