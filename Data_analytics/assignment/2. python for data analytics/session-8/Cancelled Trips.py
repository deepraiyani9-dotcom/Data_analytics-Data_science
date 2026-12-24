# Program: Skip Cancelled Trips

trip_distances = [0.8, 0, 2.5, 3, 0, 6, 10, 12, 22, 15]

for n, distance in enumerate(trip_distances, start=1):
    if distance == 0:
        continue
    if distance > 20:
        print("Trip position:", n)
        print("Distance:", distance, "km")
        break