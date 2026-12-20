order_records = [
    ('T101', 'Satellite', 'Gujarati Thali'),
    ('T102', 'Vastrapur', 'Punjabi Meal'),
    ('T103', 'Navrangpura', 'Gujarati Thali'),
    ('T104', 'Bopal', 'Jain Meal'),
    ('T105', 'Maninagar', 'Punjabi Meal')
]

print("\nOriginal Order Records:")
print(order_records)

# TypeError: Tuples are immutable
# order_records[0][1] = 'Bopal'

# Replace first tuple using slicing and concatenation
order_records = [('T101', 'Bopal', 'Gujarati Thali')] + order_records[1:]

print("\nUpdated Order Records:")
print(order_records)
