# Program: Gym Member Details

names = ["Amit", "Rahul", "Priya", "Neha", "Raj", "Riya"]
plans = ["Monthly", "Yearly", "Quarterly", "Monthly", "Yearly", "Quarterly"]
fees = [1000, 10000, 2500, 1000, 10000, 2500]

for i, (n, p, f) in zip(range(1, 7), zip(names, plans, fees)):
    print(f"{i}. {n} - {p} - Rs {f}")

member_fees = dict(zip(names, fees))
print(member_fees)