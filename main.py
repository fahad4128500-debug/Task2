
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



bill = input("Bill amount (Rs): ")
tip_percent = input("Tip percent (e.g. 10): ")


total = add_tip(Decimal(bill), tip_percent)

print("Total with tip: Rs", total)
