# Program: Trip Summary Report

trip_distances = [float(value) for value in input("Enter trip distances separated by spaces: ").split()]

short = medium = long = 0
total_km = total_fare = 0

for distance in trip_distances:
    if distance == 0:
        continue

    if distance < 3:
        short += 1
    elif distance <= 8:
        medium += 1
    else:
        long += 1

    total_km += distance
    total_fare += distance * 14

print("Category   Trips")
print("Short     ", short)
print("Medium    ", medium)
print("Long      ", long)
print("Total KM:", total_km)
print("Total Fare: Rs", total_fare)