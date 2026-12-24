# Program: Safe Amount Conversion

def safe_amount(text):
    try:
        return float(text)
    except ValueError:
        return None

for x in ["250", "1,200", "abc", "", "75.5"]:
    print(x, ":", safe_amount(x))