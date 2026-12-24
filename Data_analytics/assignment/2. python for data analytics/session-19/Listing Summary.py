# Program: Bike Listing Summary

bikes = [
    Bike("Honda Activa", 2016, 35000, 30000),
    Bike("TVS Jupiter", 2017, 30000, 35000),
    Bike("Bajaj Pulsar", 2018, 25000, 45000),
    Bike("Hero Splendor", 2019, 22000, 38000),
    Bike("Honda Shine", 2020, 18000, 50000),
    Bike("Royal Enfield", 2021, 15000, 80000),
    Bike("Suzuki Access", 2022, 10000, 42000),
    Bike("Yamaha FZ", 2023, 8000, 75000)
]

total = 0
budget_count = 0
oldest = bikes[0]

for bike in bikes:
    total += bike.price_inr

    if bike.is_budget():
        budget_count += 1

    if bike.year < oldest.year:
        oldest = bike

print("Average Price:", round(total / len(bikes), 2))
print("Oldest Bike:", oldest.description())
print("Budget Bikes:", budget_count)