vehicles = [
    Bike("Royal Enfield Classic 350", 2022, 180000, 350),
    Bike("Bajaj Pulsar 150", 2021, 120000, 150),
    Bike("TVS Apache RTR 160", 2023, 140000, 160),
    Scooter("Honda Activa 6G", 2023, 90000, 18),
    Scooter("TVS Jupiter", 2022, 85000, 21),
    Scooter("Suzuki Access 125", 2024, 95000, 21)
]

total_estimate = 0

print("\nAll Vehicle Resale Estimates:")

for vehicle in vehicles:
    estimate = vehicle.resale_estimate()
    age = 2026 - vehicle.reg_year

    print(type(vehicle).__name__, vehicle.model_name, round(estimate, 2))

    total_estimate += estimate

print("\nTotal Resale Estimate:", round(total_estimate, 2))
