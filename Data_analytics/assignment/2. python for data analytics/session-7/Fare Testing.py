test_trips = [0, 1, 1.5, 6, 10]

for distance_km in test_trips:
    if distance_km <= 0:
        print("Invalid trip")
        continue

    if distance_km <= 1.5:
        fare_inr = 30
    else:
        fare_inr = 30 + (distance_km - 1.5) * 14

    expected_fare = 30 if distance_km <= 1.5 else 30 + (distance_km - 1.5) * 14

    actual_fare = round(fare_inr, 2)

    print("Distance:", distance_km)
    print("Expected Fare:", expected_fare)
    print("Program Fare:", actual_fare)

    if expected_fare == actual_fare:
        print("PASS")
    else:
        print("FAIL")