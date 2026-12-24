# Program: Student Grade Calculation

def assign_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

for p in [95, 90, 80, 70, 60, 49.99]:
    print(p, ":", assign_grade(p))