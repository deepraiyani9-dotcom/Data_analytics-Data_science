class Vehicle:
    def __init__(self, model_name, reg_year, price_inr):
        self.model_name = model_name
        self.reg_year = reg_year
        self.price_inr = price_inr

    def resale_estimate(self):
        age = 2026 - self.reg_year
        return self.price_inr * (1 - 0.08) ** age


class Bike(Vehicle):
    def __init__(self, model_name, reg_year, price_inr, engine_cc):
        super().__init__(model_name, reg_year, price_inr)
        self.engine_cc = engine_cc

    def resale_estimate(self):
        age = 2026 - self.reg_year
        return self.price_inr * (1 - 0.10) ** age


class Scooter(Vehicle):
    def __init__(self, model_name, reg_year, price_inr, boot_litres):
        super().__init__(model_name, reg_year, price_inr)
        self.boot_litres = boot_litres

    def resale_estimate(self):
        age = 2026 - self.reg_year
        return self.price_inr * (1 - 0.07) ** age


bike1 = Bike("Royal Enfield Classic 350", 2022, 180000, 350)
scooter1 = Scooter("Honda Activa 6G", 2023, 90000, 18)

print("Bike Details:")
print("Model:", bike1.model_name)
print("Registration Year:", bike1.reg_year)
print("Price:", bike1.price_inr)
print("Engine CC:", bike1.engine_cc)

print("\nScooter Details:")
print("Model:", scooter1.model_name)
print("Registration Year:", scooter1.reg_year)
print("Price:", scooter1.price_inr)
print("Boot Litres:", scooter1.boot_litres)
