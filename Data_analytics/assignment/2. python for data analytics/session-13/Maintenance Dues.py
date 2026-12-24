# Program: Sum Monthly Maintenance Dues

dues_list = [2000, 2000, 2100, 2000, 2200, 2000,
             2100, 2000, 2000, 2200, 2100, 2000]

def sum_dues(dues_list):
    if not dues_list:
        return 0
    return dues_list[0] + sum_dues(dues_list[1:])

print("Recursive Total:", sum_dues(dues_list))
print("Normal Total:", sum(dues_list))