# Program: Trip Fare Calculation

trip_distances = [0.8, 1.5, 2.5, 3, 4, 5, 6, 8, 10, 12, 15, 18.5]

for n, distance in enumerate(trip_distances, start=1):
    fare = distance * 14
    print(f"Trip {n}: {distance} km -> Rs {fare}")