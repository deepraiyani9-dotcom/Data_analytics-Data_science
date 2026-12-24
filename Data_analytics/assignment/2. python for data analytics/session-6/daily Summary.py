repeat_customers = monday_customers & tuesday_customers

if len(monday_customers) == 0:
    repeat_rate_pct = 0.0
else:
    repeat_rate_pct = round(len(repeat_customers) / len(monday_customers) * 100, 1)

daily_summary = {
    "monday_count": len(monday_customers),
    "tuesday_count": len(tuesday_customers),
    "repeat_customers": len(repeat_customers),
    "repeat_rate_pct": repeat_rate_pct,
    "new_tuesday": len(tuesday_customers - monday_customers)
}

for key, value in daily_summary.items():
    print(key, ":", value)