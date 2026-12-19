# #  which function is call by its value called by value function.

# def add(a,b):
#     c=a+b
#     print(f"the sum of {a} and {b} is {c}")

# add(5, 10)

def add(a, b):
    c = a + b
    return c


a = int(input("enter the first number: "))
b = int(input("enter the second number: "))
result = add(a, b)
print(f"the sum of {a} and {b} is {result}")
