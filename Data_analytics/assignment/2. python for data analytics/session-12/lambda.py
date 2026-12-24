# Program: Apply Lambda Functions to All Students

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

def apply_to_all(func, items):
    return list(map(func, items))

names = apply_to_all(lambda s: s["name"].title(), students)

marks = apply_to_all(lambda s: min(s["marks"] + 5, 150), students)

grades = apply_to_all(lambda s: assign_grade(s["marks"] / 150 * 100), students)

print("Names:", names)
print("Grace Marks:", marks)
print("Grades:", grades)