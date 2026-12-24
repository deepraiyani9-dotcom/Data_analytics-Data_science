# Program: Recharge Expiry Date Calculator

from datetime import datetime, timedelta
import os

start = datetime.strptime("05/11/2025", "%d/%m/%Y")
validities = [28, 30, 84, 90, 365]

os.makedirs("recharge_out", exist_ok=True)

with open("recharge_out/expiry_dates.txt", "w") as f:
    for days in validities:
        expiry = start + timedelta(days=days)
        result = expiry.strftime("%d/%m/%Y")
        print(result)
        f.write(result + "\n")