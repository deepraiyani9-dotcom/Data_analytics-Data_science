# ==========================================
# 20 Python Programming Tasks
# Topic: Conditional Statements
# ==========================================

# Task 1: Positive, Negative, or Zero
num = float(input("Enter a number: "))
if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")


# Task 2: Even or Odd
num = int(input("\nEnter an integer: "))
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Task 3: Voting Eligibility
age = int(input("\nEnter your age: "))
if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")


# Task 4: Greatest of Two Numbers
a = float(input("\nEnter first number: "))
b = float(input("Enter second number: "))
if a > b:
    print("Greatest Number:", a)
elif b > a:
    print("Greatest Number:", b)
else:
    print("Both numbers are equal")


# Task 5: Divisibility Check
num = int(input("\nEnter a number: "))
if num % 5 == 0 and num % 11 == 0:
    print("Divisible by both 5 and 11")
else:
    print("Not divisible by both 5 and 11")


# Task 6: Greatest of Three Numbers
a = float(input("\nEnter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if a == b and b == c:
    print("All three numbers are equal")
elif a >= b and a >= c:
    print("Greatest Number:", a)
elif b >= a and b >= c:
    print("Greatest Number:", b)
else:
    print("Greatest Number:", c)


# Task 7: Student Grade Calculator
marks = float(input("\nEnter your marks (0-100): "))
if marks < 0 or marks > 100:
    print("Invalid Marks")
elif marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
else:
    print("Grade: Fail")


# Task 8: Weekday Checker
day = int(input("\nEnter day number (1-7): "))
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("Invalid Input")


# Task 9: Month Checker
month = int(input("\nEnter month number (1-12): "))
if month == 1:
    print("January - 31 Days")
elif month == 2:
    print("February - 28 or 29 Days")
elif month == 3:
    print("March - 31 Days")
elif month == 4:
    print("April - 30 Days")
elif month == 5:
    print("May - 31 Days")
elif month == 6:
    print("June - 30 Days")
elif month == 7:
    print("July - 31 Days")
elif month == 8:
    print("August - 31 Days")
elif month == 9:
    print("September - 30 Days")
elif month == 10:
    print("October - 31 Days")
elif month == 11:
    print("November - 30 Days")
elif month == 12:
    print("December - 31 Days")
else:
    print("Invalid Month Number")


# Task 10: Electricity Bill Calculator
units = float(input("\nEnter electricity units: "))
if units < 0:
    print("Invalid Units")
elif units <= 100:
    bill = units * 2
    print("Total Bill: ₹", bill)
elif units <= 200:
    bill = units * 3
    print("Total Bill: ₹", bill)
elif units <= 300:
    bill = units * 5
    print("Total Bill: ₹", bill)
else:
    bill = units * 7
    print("Total Bill: ₹", bill)


# Task 11: Login Authentication
username = input("\nEnter username: ")
password = input("Enter password: ")
if username == "admin":
    if password == "python123":
        print("Login Successful")
    else:
        print("Invalid Password")
else:
    print("Invalid Username")


# Task 12: ATM Withdrawal
balance = float(input("\nEnter account balance: "))
amount = float(input("Enter withdrawal amount: "))
if balance < 0:
    print("Invalid Account Balance")
elif amount <= 0:
    print("Invalid Withdrawal Amount")
elif amount % 100 != 0:
    print("Amount must be a multiple of 100")
elif amount > balance:
    print("Insufficient Balance")
else:
    remaining = balance - amount
    print("Withdrawal Successful")
    print("Remaining Balance: ₹", remaining)


# Task 13: Triangle Validity Checker
a = float(input("\nEnter first angle: "))
b = float(input("Enter second angle: "))
c = float(input("Enter third angle: "))
if a > 0 and b > 0 and c > 0:
    if a + b + c == 180:
        print("Valid Triangle")
    else:
        print("Invalid Triangle")
else:
    print("Invalid Triangle")


# Task 14: Leap Year Checker
year = int(input("\nEnter year: "))
if year <= 0:
    print("Invalid Year")
elif year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")


# Task 15: Character Type Checker
char = input("\nEnter a single character: ")
if len(char) != 1:
    print("Please enter only one character")
elif char >= 'A' and char <= 'Z':
    print("Uppercase Alphabet")
elif char >= 'a' and char <= 'z':
    print("Lowercase Alphabet")
elif char >= '0' and char <= '9':
    print("Digit")
else:
    print("Special Character")


# Task 16: Simple Calculator
a = float(input("\nEnter first number: "))
b = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")
if operator == '+':
    print("Result:", a + b)
elif operator == '-':
    print("Result:", a - b)
elif operator == '*':
    print("Result:", a * b)
elif operator == '/':
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid Operator")


# Task 17: Income Tax Calculator
income = float(input("\nEnter annual income: "))
if income < 0:
    print("Invalid Income")
elif income <= 250000:
    tax = income * 0
    print("Tax Amount: ₹", tax)
elif income <= 500000:
    tax = income * 0.05
    print("Tax Amount: ₹", tax)
elif income <= 1000000:
    tax = income * 0.20
    print("Tax Amount: ₹", tax)
else:
    tax = income * 0.30
    print("Tax Amount: ₹", tax)


# Task 18: Movie Ticket Pricing
age = int(input("\nEnter your age: "))
if age < 0:
    print("Invalid Age")
elif age < 5:
    print("Ticket Price: Free")
elif age <= 12:
    print("Ticket Price: ₹100")
elif age <= 18:
    print("Ticket Price: ₹150")
elif age <= 59:
    print("Ticket Price: ₹200")
else:
    print("Ticket Price: ₹120")


# Task 19: Online Shopping Discount
amount = float(input("\nEnter shopping amount: "))
if amount < 0:
    print("Invalid Shopping Amount")
elif amount < 1000:
    discount_percent = 0
elif amount < 5000:
    discount_percent = 5
elif amount < 10000:
    discount_percent = 10
else:
    discount_percent = 20

if amount >= 0:
    discount = amount * discount_percent / 100
    final_amount = amount - discount
    print("Original Amount: ₹", amount)
    print("Discount Percentage:", discount_percent, "%")
    print("Discount Amount: ₹", discount)
    print("Final Payable Amount: ₹", final_amount)


# Task 20: Employee Bonus Calculator
salary = float(input("\nEnter employee salary: "))
experience = float(input("Enter years of experience: "))
if salary < 0 or experience < 0:
    print("Invalid Salary or Experience")
elif experience < 1:
    bonus_percent = 0
elif experience <= 3:
    bonus_percent = 5
elif experience <= 6:
    bonus_percent = 10
else:
    bonus_percent = 15

if salary >= 0 and experience >= 0:
    bonus = salary * bonus_percent / 100
    final_salary = salary + bonus
    print("Original Salary: ₹", salary)
    print("Bonus Percentage:", bonus_percent, "%")
    print("Bonus Amount: ₹", bonus)
    print("Final Salary: ₹", final_salary)

