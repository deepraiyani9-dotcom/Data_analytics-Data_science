# Program: Coaching Fee Calculation

def calculate_fee(base_fee, months=6, discount_pct=0):
    total = base_fee * months
    return round(total - (total * discount_pct / 100), 2)

print(calculate_fee(2000, 6))
print(calculate_fee(base_fee=2000, months=3))
print(calculate_fee(2000))
print(calculate_fee(2000, 6, 10))