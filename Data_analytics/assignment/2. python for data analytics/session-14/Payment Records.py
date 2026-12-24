# Program: UPI CSV Payment Records

import csv

payments = [
    ["TXN01", "Rahul", 500, "SUCCESS"],
    ["TXN02", "Amit", 300, "SUCCESS"],
    ["TXN03", "Priya", 700, "FAILED"],
    ["TXN04", "Neha", 200, "SUCCESS"],
    ["TXN05", "Riya", 450, "SUCCESS"],
    ["TXN06", "Karan", 600, "FAILED"],
    ["TXN07", "Jay", 800, "SUCCESS"],
    ["TXN08", "Pooja", 250, "SUCCESS"],
    ["TXN09", "Raj", 400, "FAILED"],
    ["TXN10", "Meet", 350, "SUCCESS"],
    ["TXN11", "Krish", 550, "SUCCESS"],
    ["TXN12", "Dev", 650, "FAILED"]
]

with open("upi_payments.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["txn_id", "payee", "amount_inr", "status"])
    writer.writerows(payments)

total = 0

with open("upi_payments.csv", "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["status"] == "SUCCESS":
            total += float(row["amount_inr"])

print("Successful Payments:", total)