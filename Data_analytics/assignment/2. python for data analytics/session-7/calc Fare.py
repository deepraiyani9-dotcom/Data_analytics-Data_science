distance_km = 0.8

if distance_km <= 1.5:
    fare_inr = 30
else:
    fare_inr = 30 + (distance_km - 1.5) * 14
print(distance_km, "km =", fare_inr)

distance_km = 1.5
if distance_km <= 1.5:
    fare_inr = 30
else:
    fare_inr = 30 + (distance_km - 1.5) * 14
print(distance_km, "km =", fare_inr)

distance_km = 6
if distance_km <= 1.5:
    fare_inr = 30
else:
    fare_inr = 30 + (distance_km - 1.5) * 14
print(distance_km, "km =", fare_inr)
