# Program: Total Trip Earnings

# Load distances if they are not already provided as a variable.
if "trip_distances" not in globals():
    trip_distances = [
        float(distance.strip())
        for distance in input("Enter trip distances separated by commas: ").split(",")
        if distance.strip()
    ]

index = 0
earnings = 0

while index < len(trip_distances) and earnings < 1500:
    earnings += trip_distances[index] * 14
    index += 1

print("Trips needed:", index)
print("Final earnings: Rs", earnings)