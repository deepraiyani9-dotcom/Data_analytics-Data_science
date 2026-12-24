# Program: Late Fee Calculation

def late_fee_amount(amount, months, depth=0):
    print(" " * depth, "Month:", months, "Amount:", round(amount, 2))
    if months == 0:
        return amount
    return late_fee_amount(amount * 1.02, months - 1, depth + 1)

recursive_total = late_fee_amount(2000, 4)

amount = 2000
for i in range(4):
    amount *= 1.02

print("Recursive Total:", round(recursive_total, 2))
print("Loop Total:", round(amount, 2))