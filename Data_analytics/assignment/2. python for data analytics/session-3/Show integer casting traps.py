# Show integer casting traps

result_1 = int(float("8.25"))
result_2 = int(8.99)
result_3 = round(8.99)

print("Integer Casting Results:")

print("int(float('8.25')):", result_1, type(result_1))
print("int(8.99):", result_2, type(result_2))
print("round(8.99):", result_3, type(result_3))