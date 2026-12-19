
from decimal import Decimal, ROUND_HALF_UP

PAISA = Decimal("0.01")


def to_money(value):
    return Decimal(value).quantize(
        PAISA,
        rounding=ROUND_HALF_UP
    )


def add_tip(bill, tip_percent):
    tip = Decimal(tip_percent) / 100
    return to_money(bill * (1 + tip))


def split_equally(total, people):
    paisa = int(total * 100)
    each, leftover = divmod(paisa, people)

    shares = []

    for i in range(people):
        extra = 1 if i < leftover else 0
        shares.append(Decimal(each + extra) / 100)

    return shares


bill = input("Bill amount (Rs): ")
tip_percent = input("Tip percent (e.g. 10): ")
people = int(input("Number of friends: "))

total = add_tip(Decimal(bill), tip_percent)
shares = split_equally(total, people)

print("\nTotal with tip: Rs", total)

for i, share in enumerate(shares, start=1):
    print(f"Friend {i}: Rs {share:.2f}")

print("Total of all shares: Rs", sum(shares))
