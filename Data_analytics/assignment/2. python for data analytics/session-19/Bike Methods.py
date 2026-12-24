# Program: Bike Methods

class Bike:
    def __init__(self, model_name, year, km_driven, price_inr):
        self.model_name = model_name
        self.year = year
        self.km_driven = km_driven
        self.price_inr = price_inr

    def age(self, current_year=2026):
        return current_year - self.year

    def is_budget(self):
        return self.price_inr < 40000

    def description(self):
        return f"{self.model_name} costs Rs {self.price_inr}"

bikes = [
    Bike("Honda Activa", 2018, 25000, 35000),
    Bike("TVS Jupiter", 2020, 18000, 45000),
    Bike("Bajaj Pulsar", 2022, 12000, 70000)
]

for bike in bikes:
    print("Model:", bike.model_name, "| Age:", bike.age(2026),
          "| Budget:", bike.is_budget(), "| Description:", bike.description())