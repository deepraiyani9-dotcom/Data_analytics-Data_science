class BikeListing:
    def __init__(self, reserve_price):
        self.reserve_price = reserve_price

    @property
    def reserve_price(self):
        return self.__reserve_price

    @reserve_price.setter
    def reserve_price(self, value):
        if value < 5000 or value > 200000:
            raise ValueError("Price must be between 5000 and 200000")
        self.__reserve_price = value


listing = BikeListing(30000)

test_prices = [10000, 30000, 3000, 250000]

for price in test_prices:
    try:
        listing.reserve_price = price
        print(price, "ACCEPTED")
    except ValueError as e:
        print(price, "REJECTED:", e)