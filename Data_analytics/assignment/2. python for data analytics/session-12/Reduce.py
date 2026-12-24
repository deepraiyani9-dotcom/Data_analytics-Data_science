# Program: Fee Collection Using Reduce

from functools import reduce

fees = [2000, 2500, 3000, 1500, 3500, 4000, 1800, 2200, 2800, 3200]

total = reduce(lambda a, b: a + b, fees)
highest = reduce(lambda a, b: a if a > b else b, fees)

print("Total Fees:", total)
print("Highest Payment:", highest)