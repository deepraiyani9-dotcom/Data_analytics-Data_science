# Program: Student Percentage Calculation

students = [
    {"name": "Amit", "marks": 120},
    {"name": "Rahul", "marks": 135},
    {"name": "Priya", "marks": 110},
    {"name": "Neha", "marks": 95},
    {"name": "Karan", "marks": 80},
    {"name": "Riya", "marks": 145},
    {"name": "Jay", "marks": 100},
    {"name": "Pooja", "marks": 130},
    {"name": "Raj", "marks": 90},
    {"name": "Meet", "marks": 115}
]

percentages = list(map(lambda s: round(s["marks"] / 150 * 100, 1), students))
print(percentages)