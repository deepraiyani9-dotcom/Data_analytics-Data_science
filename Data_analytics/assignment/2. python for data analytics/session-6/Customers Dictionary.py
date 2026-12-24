customers = {
    "C101": {"name": "Rahul", "area": "Rajkot", "plan": "Monthly"},
    "C102": {"name": "Amit", "area": "Surat", "plan": "Weekly"},
    "C103": {"name": "Priya", "area": "Ahmedabad", "plan": "Daily"},
    "C104": {"name": "Neha", "area": "Vadodara", "plan": "Monthly"},
    "C105": {"name": "Karan", "area": "Jamnagar", "plan": "Weekly"}
}

print(customers["C101"]["area"])
print(customers["C103"].get("diet_note", "none"))
print(list(customers.keys()))
print(len(customers))