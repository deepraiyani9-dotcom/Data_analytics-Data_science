order_ids = ['T101', 'T102', 'T103', 'T104', 'T105', 'T106', 'T107', 'T108']

print("Initial Order IDs:", order_ids)
print("Length:", len(order_ids))

order_ids.append('T109')
print("\nAfter append():", order_ids)
print("Length:", len(order_ids))

order_ids.extend(['T110', 'T111'])
print("\nAfter extend():", order_ids)
print("Length:", len(order_ids))

order_ids.pop()
print("\nAfter pop():", order_ids)
print("Length:", len(order_ids))
