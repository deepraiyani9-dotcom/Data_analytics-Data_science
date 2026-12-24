# Program: Payment Processing

def success_rate(success, total):
    try:
        return round(success / total * 100, 2)
    except ZeroDivisionError:
        return 0

def process_payments(rows):
    good = bad = 0

    with open("bad_rows.txt", "w") as f:
        for row in rows:
            try:
                amount = float(row[2])
                good += 1
            except (ValueError, IndexError):
                bad += 1
                f.write(str(row) + "\n")

    print("Good Rows:", good)
    print("Bad Rows:", bad)
    print("Success Rate:", success_rate(good, good + bad), "%")

rows = [
    ["T1", "Rahul", "250"],
    ["T2", "Amit", "abc"],
    ["T3", "Priya", "500"],
    ["T4", "Neha", ""],
    ["T5", "Riya", "300"],
    ["T6", "Jay", "400"],
    ["T7", "Raj", "xyz"],
    ["T8", "Meet", "200"],
    ["T9", "Pooja", "150"],
    ["T10", "Dev", "350"]
]

process_payments(rows)