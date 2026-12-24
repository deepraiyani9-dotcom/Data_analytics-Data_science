menu_prices = {
    "Gujarati Thali": 120, "Punjabi Thali": 150,
    "Masala Dosa": 80, "Pav Bhaji": 100,
    "Veg Biryani": 130, "Paneer Tikka": 180
}
print(menu_prices)

menu_prices["Dal Khichdi"] = 90
menu_prices["Chole Bhature"] = 110
print(menu_prices)

menu_prices["Gujarati Thali"] = round(120 * 1.10)
menu_prices["Punjabi Thali"] = round(150 * 1.10)
print(menu_prices)

menu_prices.pop("Masala Dosa")
print(menu_prices)

