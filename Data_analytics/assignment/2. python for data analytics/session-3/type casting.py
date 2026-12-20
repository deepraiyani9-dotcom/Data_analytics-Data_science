# Create sale item using type casting

item_name = str("Rice")
price_inr = float("46.50")
quantity_kg = int("12")
is_organic = bool("True")

print("Name          Value          Type")

print("item_name:", item_name, type(item_name))
print("price_inr:", price_inr, type(price_inr))
print("quantity_kg:", quantity_kg, type(quantity_kg))
print("is_organic:", is_organic, type(is_organic))

line_total = float(price_inr * quantity_kg)

print("Line Total:", round(line_total, 2))