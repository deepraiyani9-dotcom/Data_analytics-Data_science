test_prices = [0, -100, 500, 5000, 30000, 250000]

print("\nReserve Price Validation:")

for price in test_prices:
    try:
        listing.reserve_price = price
        print(price, "ACCEPTED")
        print("Final Price:", listing.final_price())

    except ValueError as e:
        print(price, "REJECTED:", e)