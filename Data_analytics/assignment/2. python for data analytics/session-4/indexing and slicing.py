# Extract details from SKU code

sku = "KIR-2025-GUJ-00123"

year = sku[4:8]
state_code = sku[-9:-6]
serial_number = sku[-5:]

print("Year:", year)
print("State Code:", state_code)
print("Serial Number:", serial_number)

print("Reversed SKU:", sku[::-1])