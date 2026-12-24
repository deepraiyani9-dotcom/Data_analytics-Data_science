# Program: Filter and Top 3 Students

above_75 = list(filter(lambda s: s["marks"] / 150 * 100 > 75, students))

print("Count:", len(above_75))
print("Names:", list(map(lambda s: s["name"], above_75)))

top_3 = sorted(students, key=lambda s: s["marks"], reverse=True)

for s in top_3[:3]:
    print(s["name"], s["marks"])