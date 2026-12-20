# Create receipt items

item_1 = "Toor Dal"
quantity_1 = 2
amount_1 = 336.00

item_2 = "Sugar"
quantity_2 = 1
amount_2 = 45.00

item_3 = "Wheat Atta"
quantity_3 = 5
amount_3 = 225.00

item_4 = "Tata Salt"
quantity_4 = 2
amount_4 = 56.00

# Calculate total

total = amount_1 + amount_2 + amount_3 + amount_4

# Print receipt

print("--------------- KIRANA RECEIPT ---------------")
print(f"{'Item Name':<15}{'Qty':>6}{'Amount':>10}")
print("-" * 35)

print(f"{item_1:<15}{quantity_1:>6}{amount_1:>10,.2f}")
print(f"{item_2:<15}{quantity_2:>6}{amount_2:>10,.2f}")
print(f"{item_3:<15}{quantity_3:>6}{amount_3:>10,.2f}")
print(f"{item_4:<15}{quantity_4:>6}{amount_4:>10,.2f}")

print("-" * 35)

print("Total Amount: Rs. {:,.2f}".format(total))
print("----------------------------------------------")