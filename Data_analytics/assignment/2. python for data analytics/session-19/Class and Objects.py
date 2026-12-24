# Program: Bike Class and Objects

class Bike:
    def __init__(self, model_name, year, km_driven, price_inr):
        self.model_name = model_name
        self.year = year
        self.km_driven = km_driven
        self.price_inr = price_inr

bike1 = Bike("Honda Activa", 2018, 25000, 35000)
bike2 = Bike("TVS Jupiter", 2020, 18000, 45000)
bike3 = Bike("Bajaj Pulsar", 2022, 12000, 70000)

for bike in [bike1, bike2, bike3]:
    print("Model:", bike.model_name, "| Year:", bike.year,
          "| KM:", bike.km_driven, "| Price:", bike.price_inr)