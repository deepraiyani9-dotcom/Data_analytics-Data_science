# Program: Global Maintenance Total

maintenance_total = 0

def add_due(amount):
    global maintenance_total
    maintenance_total += amount

def local_due():
    maintenance_total = 500
    print("Local Total:", maintenance_total)

print("Before:", maintenance_total)
add_due(2000)
print("After Add:", maintenance_total)
local_due()
print("After Local:", maintenance_total)

# print(maintenance_total) before assignment inside a local function