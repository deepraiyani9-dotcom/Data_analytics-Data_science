# Split item record using split()

record = "Toor Dal|1|168|42"

data = record.split("|")

item = data[0]
pack_kg = int(data[1])
price_inr = int(data[2])
stock = int(data[3])

print(item.upper(), "pack of", pack_kg, "KG costs Rs.", price_inr, "and stock is", stock)