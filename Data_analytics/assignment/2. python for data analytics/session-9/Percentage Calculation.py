# Program: Student Percentage Calculation

def calculate_percentage(marks_obtained, max_marks):
    return round((marks_obtained / max_marks) * 100, 2)

print(calculate_percentage(450, 500))
print(calculate_percentage(380, 500))
print(calculate_percentage(420, 500))