from confident_version import settle_up

group = {"Ana": -40, "Ben": -30, "Cy": 30, "Dee": 20, "Eli": 20}

print("the function says:")
for payer, payee, amount in settle_up(group):
    print(f"  {payer} pays {payee} {amount}")
print("total:", len(settle_up(group)), "payments")

by_hand = [("Ben", "Cy", 30), ("Ana", "Dee", 20), ("Ana", "Eli", 20)]
print("by hand:")
for payer, payee, amount in by_hand:
    print(f"  {payer} pays {payee} {amount}")
print("total:", len(by_hand), "payments")
