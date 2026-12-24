# Program: Data Usage Statistics

import statistics
import math

usage = [1.5, 2.5, 3, 4, 5, 2, 3.5, 4.5]

print("Mean:", round(statistics.mean(usage), 2))
print("Median:", round(statistics.median(usage), 2))
print("Standard Deviation:", round(statistics.stdev(usage), 2))

print("Recharges:", math.ceil(100 / 28))