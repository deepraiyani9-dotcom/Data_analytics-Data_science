for distance_km in [0.8, 3, 8, 26]:
    if distance_km < 3:
        trip_label = "Short"
    elif distance_km <= 8:
        trip_label = "Medium"
    elif distance_km <= 25:
        trip_label = "Long"
    else:
        trip_label = "Outstation"
    print(distance_km, "km:", trip_label)