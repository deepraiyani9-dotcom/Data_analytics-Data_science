# Program: UPI Payee Summary

import json

payee_summary = {}

for txn, payee, amount, status in payments:
    if status == "SUCCESS":
        payee_summary[payee] = payee_summary.get(payee, 0) + amount

with open("payee_summary.json", "w") as f:
    json.dump(payee_summary, f, indent=2)

with open("payee_summary.json", "r") as f:
    data = json.load(f)

print("Highest Payee:", max(data, key=data.get))