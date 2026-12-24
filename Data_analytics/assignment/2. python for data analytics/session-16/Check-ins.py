# Program: Gym Daily Check-ins

def daily_checkins(days):
    for day in range(1, days + 1):
        yield 40 + (day * 7) % 25

it = daily_checkins(14)
total = 0

for i in range(3):
    x = next(it)
    print(x)
    total += x

for x in it:
    print(x)
    total += x

print("Total Check-ins:", total)