class BikeListing:
    def __init__(self, reserve_price):
        self.__reserve_price = reserve_price

    def get_reserve_price(self):
        return self.__reserve_price

    def set_reserve_price(self, value):
        if value <= 0:
            raise ValueError("Reserve price must be greater than 0")
        self.__reserve_price = value


listing = BikeListing(25000)

print("Reserve Price:", listing.get_reserve_price())
