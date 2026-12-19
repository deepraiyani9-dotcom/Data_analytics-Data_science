# Basic tuple example

student = ("Rahul", 21, "Python")

print("Basic tuple:", student)
print("Name:", student[0])
print("Age:", student[1])

# Tuple unpacking
name, age, course = student
print(f"{name} is {age} years old and studies {course}.")

# Tuples are immutable
try:
    student[1] = 22
except TypeError as error:
    print("Tuple is immutable:", error)


# Advanced tuple example: store and process employee records
employees = (
    ("Asha", 55000),
    ("Jay", 72000),
    ("Meera", 68000),
    ("Dev", 72000),
)

# Sort by salary in descending order, then return the names
highest_salaries = sorted(
    employees,
    key=lambda employee: employee[1],
    reverse=True,
)

names, salaries = zip(*highest_salaries)
average_salary = sum(salaries) / len(salaries)

print("\nAdvanced tuple example")
print("Highest salary record:", highest_salaries[0])
print("Employee names:", names)
print("Average salary:", average_salary)