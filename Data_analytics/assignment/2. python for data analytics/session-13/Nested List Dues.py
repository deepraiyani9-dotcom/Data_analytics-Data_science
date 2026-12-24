# Program: Nested List Dues

def total_nested(block):
    total = 0
    for item in block:
        if type(item) is list:
            total += total_nested(item)
        else:
            total += item
    return total

block = [[2000, 2100, 2000, 2200],
         [2000, 2100, 2200, 2000],
         [2100, 2000, 2200, 2000]]

print("Grand Total:", total_nested(block))
print("Check Total:", sum(sum(floor) for floor in block))