# Clean item names using strip(), replace() and title()

item_1 = " toor-DAL 1kg "
item_2 = "SUGAR (loose)"
item_3 = " aashirvaad atta-10KG"
item_4 = "tata-salt 1kg "

item_1 = item_1.strip().replace("-", " ").title()
item_2 = item_2.strip().replace("(", "").replace(")", "").title()
item_3 = item_3.strip().replace("-", " ").title()
item_4 = item_4.strip().replace("-", " ").title()

print(item_1)
print(item_2)
print(item_3)
print(item_4)