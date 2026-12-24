# Program: Fest Ticket Revenue Summary

import json

amounts = list(map(int, re.findall(r'Rs\s?(\d+)', messages)))

revenue = sum(amounts)

summary = {
    "email_count": len(emails),
    "phone_count": len(phones),
    "revenue_total": revenue
}

print("Ticket Count:", len(amounts))
print("Total Revenue: Rs", revenue)

with open("fest_summary.json", "w") as f:
    json.dump(summary, f, indent=2)