# Program: Gym Member Iterator

members = ["G101", "G102", "G103", "G104", "G105", "G106"]

it = iter(members)

for i in range(6):
    print(next(it))

print(next(it, "END"))