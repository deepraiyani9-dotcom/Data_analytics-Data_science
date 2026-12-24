
monday_customers = {"C101", "C102", "C103", "C104", "C105", "C106", "C107", "C108"}
tuesday_customers = {"C103", "C104", "C105", "C109", "C110", "C111", "C112", "C113"}

print(monday_customers | tuesday_customers)
print(monday_customers & tuesday_customers)
print(tuesday_customers - monday_customers)

print(len(monday_customers | tuesday_customers))
print(len(monday_customers & tuesday_customers))
print(len(tuesday_customers - monday_customers))
