# Program: Student Report Generation
# Program: Student Report Generation

def calculate_percentage(marks, max_marks):
    return round((marks / max_marks) * 100, 2)


def assign_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"

def build_report_line(name, marks, max_marks=100):
    percentage = calculate_percentage(marks, max_marks)
    grade = assign_grade(percentage)
    return f"{name} | {percentage}% | {grade}"

students = [
    ("Amit", 78),
    ("Rahul", 95),
    ("Priya", 85),
    ("Neha", 65),
    ("Karan", 49),
    ("Riya", 90)
]

total = 0

for name, marks in students:
    print(build_report_line(name, marks))
    total += calculate_percentage(marks, 100)

print("Class Average:", round(total / len(students), 2), "%")