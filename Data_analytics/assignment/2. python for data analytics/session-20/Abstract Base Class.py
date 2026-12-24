from abc import ABC, abstractmethod


class Listing(ABC):

    @abstractmethod
    def final_price(self):
        pass


# listing = Listing()  # TypeError: Cannot instantiate abstract class


class BikeListing(Listing):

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

    def final_price(self):
        transfer_fee = self.reserve_price * 0.02
        return self.reserve_price + transfer_fee


listing = BikeListing(30000)

print("\nReserve Price:", listing.reserve_price)
print("Final Price with 2% Transfer Fee:", listing.final_price())