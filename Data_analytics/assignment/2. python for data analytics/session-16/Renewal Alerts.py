# Program: Gym Renewal Alerts

def renewal_alerts(members):
    for m in members:
        if m["days_left"] <= 7:
            yield f'{m["name"]} renewal in {m["days_left"]} days'

members = [
    {"name": "Amit", "days_left": 3},
    {"name": "Rahul", "days_left": 10},
    {"name": "Priya", "days_left": 5},
    {"name": "Neha", "days_left": 15},
    {"name": "Raj", "days_left": 7},
    {"name": "Riya", "days_left": 2},
    {"name": "Jay", "days_left": 20},
    {"name": "Meet", "days_left": 6}
]

alerts = renewal_alerts(members)
print(alerts)

count = 0
for alert in alerts:
    print(alert)
    count += 1

print("Total Alerts:", count)