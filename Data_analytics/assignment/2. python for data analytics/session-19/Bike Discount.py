# Program: Bike Discount

class Bike:
    dealer_name = "Rajkot Two Wheeler Deals"

    def __init__(self, model_name, year, km_driven, price_inr):
        self.model_name = model_name
        self.year = year
        self.km_driven = km_driven
        self.price_inr = price_inr

    def apply_discount(self, percent):
        self.price_inr -= self.price_inr * percent / 100
        return round(self.price_inr)

bike = Bike("Honda Activa", 2018, 25000, 35000)

print("Dealer:", Bike.dealer_name)
print("Before Discount:", bike.price_inr)
print("After 10% Discount:", bike.apply_discount(10))