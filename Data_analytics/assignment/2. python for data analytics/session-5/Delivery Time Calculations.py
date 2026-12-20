delivery_minutes = [18, 24, 31, 42, 47, 52, 36, 49]

print("\nDelivery Minutes:", delivery_minutes)
print("Fastest Delivery:", min(delivery_minutes))
print("Slowest Delivery:", max(delivery_minutes))
print("Average Delivery:", round(sum(delivery_minutes) / len(delivery_minutes), 1))
print("3 Slowest Deliveries:", sorted(delivery_minutes, reverse=True)[:3])
