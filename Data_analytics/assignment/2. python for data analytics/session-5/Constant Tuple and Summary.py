AREAS = ('Satellite', 'Vastrapur', 'Bopal')

print("\nAvailable Areas:", AREAS)
print("Is Bopal Available?", 'Bopal' in AREAS)

count = len(delivery_minutes)
fastest = min(delivery_minutes)
slowest = max(delivery_minutes)
average = round(sum(delivery_minutes) / count, 1)

summary = (count, fastest, slowest, average)

count, fastest, slowest, average = summary

print("\nDelivery Summary:", summary)
print("Total Deliveries:", count)
print("Fastest Delivery:", fastest)
print("Slowest Delivery:", slowest)
print("Average Delivery:", average)