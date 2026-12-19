
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from fractions import Fraction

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


def split_by_fractions(total, fractions):
    parts = [Fraction(f) for f in fractions]

    if sum(parts) != 1:
        raise ValueError("Fractions must add up to 1")

    shares = [
        to_money(total * part.numerator / part.denominator)
        for part in parts
    ]

    shares[-1] += total - sum(shares)

    return shares


try:
    bill = Decimal(input("Bill amount (Rs): "))
    tip_percent = Decimal(input("Tip percent: "))
    people = int(input("Number of friends: "))

    if not bill.is_finite() or bill < 0:
        raise ValueError("Bill must be a valid non-negative amount")

    if not tip_percent.is_finite() or tip_percent < 0:
        raise ValueError("Tip must be a valid non-negative amount")

    if people <= 0:
        raise ValueError("Number of friends must be greater than zero")

    total = add_tip(bill, tip_percent)

    shares = split_equally(total, people)

    print("\nTotal with tip: Rs", total)

    for i, share in enumerate(shares, start=1):
        print(f"Friend {i}: Rs {share:.2f}")

    print("Total of all shares: Rs", sum(shares))

    fractions = ["1/2", "1/3", "1/6"]
    uneven_shares = split_by_fractions(total, fractions)

    print("\nUneven Split:")

    for i, share in enumerate(uneven_shares, start=1):
        print(f"Friend {i}: Rs {share:.2f}")

    print("Total of uneven shares: Rs", sum(uneven_shares))

except (ValueError, InvalidOperation, ZeroDivisionError) as error:
    print("Error:", error)
