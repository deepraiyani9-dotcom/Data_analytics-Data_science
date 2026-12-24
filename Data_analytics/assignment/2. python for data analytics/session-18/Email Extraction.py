# Program: Fest Email Extraction

import re

messages = """Amit amit01@example.com
Rahul rahul02@example.com
Priya priya03@example.com
Neha neha04@example.com
Raj raj05@example.com
Riya riya06@example.com
Jay jay07@example.com
Meet meet08@example.com
Dev dev09@example.com
Karan karan10@example.com
Pooja pooja11@example.com
Krish krish12@example.com
Manu manu@@example.com
Ravi ravi@.com
Maya maya@example
"""

with open("fest_messages.txt", "w") as f:
    f.write(messages)

emails = re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', messages)
print(emails)
print("Email Count:", len(emails))