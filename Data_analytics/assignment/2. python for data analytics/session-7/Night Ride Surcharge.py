for hour_24, has_luggage in [(10, False), (23, False), (2, True), (20, True)]:
    distance_km = 6
    fare_inr = 30 + (distance_km - 1.5) * 14

    if hour_24 >= 22 or hour_24 < 5:
        fare_inr = fare_inr * 1.25
        if has_luggage == True:
            fare_inr = fare_inr + 20

    print("Hour:", hour_24, "Luggage:", has_luggage, "Final Fare:", round(fare_inr, 2))
