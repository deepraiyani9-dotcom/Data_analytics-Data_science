# Program: Phone and Date Extraction

messages += """
Amit 9876543210 14/02/2026 Rs 250
Rahul 8765432109 15/02/2026 Rs 300
Priya 7654321098 16/02/2026 Rs 200
"""

with open("fest_messages.txt", "w") as f:
    f.write(messages)

phones = re.findall(r'\b[6-9]\d{9}\b', messages)
print("Phone Count:", len(phones))

for line_no, line in enumerate(messages.splitlines(), 1):
    date = re.search(r'\d{2}/\d{2}/\d{4}', line)
    if date:
        print("First Date:", date.group(), "Line:", line_no)
        break