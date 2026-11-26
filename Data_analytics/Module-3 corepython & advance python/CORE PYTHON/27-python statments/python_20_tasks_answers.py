# # Python Practice: 20 Task-Based Questions on Loops and Conditionals


# # Q1. Even or Odd Counter
# even_count = 0
# odd_count = 0

# for i in range(5):
#     number = int(input("Enter a number: "))
#     if number % 2 == 0:
#         even_count += 1
#     else:
#         odd_count += 1

# print("Total even numbers:", even_count)
# print("Total odd numbers:", odd_count)


# # Q2. Positive, Negative and Zero Counter
# positive_count = 0
# negative_count = 0
# zero_count = 0

# for i in range(5):
#     number = float(input("Enter a number: "))
#     if number > 0:
#         positive_count += 1
#     elif number < 0:
#         negative_count += 1
#     else:
#         zero_count += 1

# print("Positive numbers:", positive_count)
# print("Negative numbers:", negative_count)
# print("Zeros:", zero_count)

# # Q3. Multiplication Table and Sum
# number = int(input("Enter a number: "))
# total = 0

# for i in range(1, 11):
#     result = number * i
#     print(number, "x", i, "=", result)
#     total += result

# print("Sum of multiplication results:", total)


# # Q4. Sum of Digits
# number = int(input("Enter an integer: "))
# number = abs(number)
# digit_sum = 0

# while number > 0:
#     digit = number % 10
#     digit_sum += digit
#     number //= 10

# print("Sum of digits:", digit_sum)


# Q5. Number Guessing Game
# secret_number = 37

# while True:
#     guess = int(input("Guess the secret number: "))

#     if guess > secret_number:
#         print("Too High")
#     elif guess < secret_number:
#         print("Too Low")
#     else:
#         print("Correct! You guessed the number.")
#         break


# # Q6. Electricity Bill Calculator
# units = float(input("Enter electricity units consumed: "))

# if units < 0:
#     print("Units cannot be negative.")
# elif units <= 100:
#     bill = units * 5
#     print("Electricity bill: Rs.", bill)
# elif units <= 200:
#     bill = (100 * 5) + ((units - 100) * 7)
#     print("Electricity bill: Rs.", bill)
# else:
#     bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
#     print("Electricity bill: Rs.", bill)


# # Q7. Prime Number Checker
# number = int(input("Enter a number: "))

# if number <= 1:
#     print(number, "is not a prime number.")
# else:
#     is_prime = True

#     for i in range(2, number):
#         if number % i == 0:
#             is_prime = False
#             break

#     if is_prime:
#         print(number, "is a prime number.")
#     else:
#         print(number, "is not a prime number.")


# # Q8. Factorial Calculator
# number = int(input("Enter a non-negative number: "))

# if number < 0:
#     print("Factorial is not defined for negative numbers.")
# else:
#     factorial = 1

#     for i in range(1, number + 1):
#         factorial *= i

#     print("Factorial:", factorial)


# # Q9. ATM Simulation
# balance = 5000

# while True:
#     print("\n----- ATM MENU -----")
#     print("1. Check Balance")
#     print("2. Deposit Money")
#     print("3. Withdraw Money")
#     print("4. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         print("Available balance: Rs.", balance)

#     elif choice == "2":
#         amount = float(input("Enter deposit amount: "))
#         if amount > 0:
#             balance += amount
#             print("Deposit successful.")
#             print("New balance: Rs.", balance)
#         else:
#             print("Deposit amount must be greater than zero.")

#     elif choice == "3":
#         amount = float(input("Enter withdrawal amount: "))
#         if amount <= 0:
#             print("Withdrawal amount must be greater than zero.")
#         elif amount > balance:
#             print("Insufficient balance.")
#         else:
#             balance -= amount
#             print("Withdrawal successful.")
#             print("Remaining balance: Rs.", balance)

#     elif choice == "4":
#         print("Thank you for using the ATM.")
#         break

#     else:
#         print("Invalid choice. Please try again.")


# # Q10. Student Grade Calculator
# mark1 = float(input("Enter marks for subject 1: "))
# mark2 = float(input("Enter marks for subject 2: "))
# mark3 = float(input("Enter marks for subject 3: "))
# mark4 = float(input("Enter marks for subject 4: "))
# mark5 = float(input("Enter marks for subject 5: "))

# if (mark1 < 0 or mark1 > 100 or mark2 < 0 or mark2 > 100
#         or mark3 < 0 or mark3 > 100 or mark4 < 0 or mark4 > 100
#         or mark5 < 0 or mark5 > 100):
#     print("Invalid marks. Enter marks between 0 and 100.")
# else:
#     total = mark1 + mark2 + mark3 + mark4 + mark5
#     percentage = total / 5

#     print("Total marks:", total, "/ 500")
#     print("Percentage:", percentage, "%")

#     if percentage >= 90:
#         grade = "A+"
#     elif percentage >= 80:
#         grade = "A"
#     elif percentage >= 70:
#         grade = "B"
#     elif percentage >= 60:
#         grade = "C"
#     elif percentage >= 40:
#         grade = "D"
#     else:
#         grade = "Fail"

#     print("Grade:", grade)

#     if (mark1 < 35 or mark2 < 35 or mark3 < 35
#             or mark4 < 35 or mark5 < 35):
#         print("Warning: At least one subject has marks below 35.")
#     else:
#         print("No subject is below 35.")


# # Q11. Palindrome Number
# number = int(input("Enter an integer: "))

# if number < 0:
#     print("Negative numbers are not treated as palindrome here.")
# else:
#     original = number
#     reversed_number = 0

#     while number > 0:
#         digit = number % 10
#         reversed_number = reversed_number * 10 + digit
#         number //= 10

#     if original == reversed_number:
#         print("Palindrome")
#     else:
#         print("Not a palindrome")


# # Q12. Armstrong Number Checker
# number = int(input("Enter a non-negative integer: "))

# if number < 0:
#     print("Enter a non-negative number.")
# else:
#     original = number
#     temp = number
#     digit_count = 0

#     if temp == 0:
#         digit_count = 1
#     else:
#         while temp > 0:
#             digit_count += 1
#             temp //= 10

#     temp = number
#     digit_sum = 0

#     while temp > 0:
#         digit = temp % 10
#         digit_sum += digit ** digit_count
#         temp //= 10

#     if digit_sum == original:
#         print("Armstrong Number")
#     else:
#         print("Not an Armstrong Number")


# # Q13. Fibonacci Series
# terms = int(input("Enter the number of terms: "))

# if terms <= 0:
#     print("Enter a positive number of terms.")
# else:
#     first = 0
#     second = 1

#     for i in range(terms):
#         print(first, end=" ")
#         next_number = first + second
#         first = second
#         second = next_number

#     print()

# # Q14. Login Authentication System
# correct_username = "admin"
# correct_password = "python123"
# attempts = 0
# logged_in = False

# while attempts < 3:
#     username = input("Enter username: ")
#     password = input("Enter password: ")

#     if username == correct_username and password == correct_password:
#         print("Login Successful")
#         logged_in = True
#         break
#     else:
#         attempts += 1
#         print("Incorrect username or password.")
#         print("Attempts remaining:", 3 - attempts)

# if not logged_in:
#     print("Account Locked")


# # Q15. Find All Prime Numbers in a Range
# start = int(input("Enter starting number: "))
# end = int(input("Enter ending number: "))
# prime_count = 0

# if start > end:
#     print("Starting number must not be greater than ending number.")
# else:
#     print("Prime numbers:")

#     for number in range(start, end + 1):
#         if number <= 1:
#             continue

#         is_prime = True

#         for divisor in range(2, number):
#             if number % divisor == 0:
#                 is_prime = False
#                 break

#         if is_prime:
#             print(number, end=" ")
#             prime_count += 1

#     print("\nTotal prime numbers:", prime_count)


# # Q16. Pattern Printing Using Nested Loops
# print("Increasing pattern:")

# for row in range(1, 6):
#     for column in range(1, row + 1):
#         print("*", end=" ")
#     print()

# print("Decreasing pattern:")

# for row in range(5, 0, -1):
#     for column in range(1, row + 1):
#         print("*", end=" ")
#     print()


# # Q17. Number Pattern Generator
# print("First pattern:")

# for row in range(1, 6):
#     for column in range(1, row + 1):
#         print(column, end=" ")
#     print()

# print("Second pattern:")

# for row in range(1, 6):
#     for column in range(1, row + 1):
#         print(row, end=" ")
#     print()


# # Q18. Find the Largest and Second-Largest Distinct Numbers
# largest = None
# second_largest = None

# for i in range(10):
#     number = float(input("Enter a number: "))

#     if largest is None or number > largest:
#         if largest is not None:
#             second_largest = largest
#         largest = number

#     elif number != largest and (second_largest is None or number > second_largest):
#         second_largest = number

# print("Largest number:", largest)

# if second_largest is None:
#     print("There is no second-largest distinct number.")
# else:
#     print("Second-largest distinct number:", second_largest)


# # Q19. Shopping Billing System
# total_bill = 0

# while True:
#     print("\n----- PRODUCT MENU -----")
#     print("1. Notebook  - Rs. 100")
#     print("2. Pen       - Rs. 20")
#     print("3. Bag       - Rs. 800")
#     print("4. Bottle    - Rs. 250")
#     print("5. Calculator- Rs. 500")
#     print("6. Finish Shopping")

#     choice = input("Select a product: ")

#     if choice == "6":
#         break

#     elif choice == "1":
#         product_name = "Notebook"
#         price = 100
#     elif choice == "2":
#         product_name = "Pen"
#         price = 20
#     elif choice == "3":
#         product_name = "Bag"
#         price = 800
#     elif choice == "4":
#         product_name = "Bottle"
#         price = 250
#     elif choice == "5":
#         product_name = "Calculator"
#         price = 500
#     else:
#         print("Invalid product choice.")
#         continue

#     quantity = int(input("Enter quantity: "))

#     if quantity <= 0:
#         print("Quantity must be greater than zero.")
#         continue

#     item_total = price * quantity
#     total_bill += item_total
#     print(product_name, "total: Rs.", item_total)

# print("\nTotal bill before discount: Rs.", total_bill)

# if total_bill >= 10000:
#     discount_rate = 20
# elif total_bill >= 5000:
#     discount_rate = 10
# elif total_bill >= 1000:
#     discount_rate = 5
# else:
#     discount_rate = 0

# discount = total_bill * discount_rate / 100
# final_bill = total_bill - discount

# print("Discount:", discount_rate, "%")
# print("Discount amount: Rs.", discount)
# print("Final bill: Rs.", final_bill)


# # Q20. Mini Bank Management System
# # Transaction history is stored in a string to avoid using a list.
# account_name = input("Enter account holder name: ")
# balance = float(input("Enter initial balance: "))

# while balance < 0:
#     print("Initial balance cannot be negative.")
#     balance = float(input("Enter initial balance: "))

# transaction_history = "Account opened with balance: Rs. " + str(balance) + "\n"

# while True:
#     print("\n----- MINI BANK MENU -----")
#     print("1. Deposit Money")
#     print("2. Withdraw Money")
#     print("3. Check Balance")
#     print("4. Transaction History")
#     print("5. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         amount = float(input("Enter deposit amount: "))

#         if amount <= 0:
#             print("Deposit amount must be greater than zero.")
#         else:
#             balance += amount
#             transaction_history += "Deposit: Rs. " + str(amount) + "\n"
#             print("Deposit successful.")
#             print("Current balance: Rs.", balance)

#     elif choice == "2":
#         amount = float(input("Enter withdrawal amount: "))

#         if amount <= 0:
#             print("Withdrawal amount must be greater than zero.")
#         elif amount > balance:
#             print("Insufficient balance.")
#         else:
#             balance -= amount
#             transaction_history += "Withdrawal: Rs. " + str(amount) + "\n"
#             print("Withdrawal successful.")
#             print("Current balance: Rs.", balance)

#     elif choice == "3":
#         print("Account holder:", account_name)
#         print("Available balance: Rs.", balance)

#     elif choice == "4":
#         print("\n----- TRANSACTION HISTORY -----")
#         print(transaction_history)

#     elif choice == "5":
#         print("Thank you for using Mini Bank.")
#         break

#     else:
#         print("Invalid menu choice. Please try again.")
