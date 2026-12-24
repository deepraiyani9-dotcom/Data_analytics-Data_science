# Program: Phone Number Masking

masked = re.sub(r'\b[6-9]\d{6}(\d{4})\b', r'XXXXXX\1', messages)

with open("fest_messages_masked.txt", "w") as f:
    f.write(masked)

print(masked)