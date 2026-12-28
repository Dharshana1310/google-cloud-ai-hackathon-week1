# practice_exercises.py
# Week 1: Five Beginner-Level Programming Exercises
# Google Cloud AI Hackathon - Domain 1: AI & Data Intelligence

print("=== Week 1 Python Practice Exercises ===")

# Exercise 1: Personal Greeting and Age Calculation
print("\n--- Exercise 1: Greeting and Birth Year ---")
user_name = input("Enter your name: ")
current_age = int(input("Enter your age: "))
current_year = 2026
birth_year = current_year - current_age
print(f"Hello, {user_name}! You were likely born in {birth_year}.")

# Exercise 2: Simple Calculator (Sum, Difference, Product, Division)
print("\n--- Exercise 2: Simple Calculator ---")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print(f"Sum: {num1 + num2}")
print(f"Difference: {num1 - num2}")
print(f"Product: {num1 * num2}")
if num2 != 0:
    print(f"Division: {num1 / num2:.2f}")
else:
    print("Division: Cannot divide by zero.")

# Exercise 3: Even or Odd Number Checker
print("\n--- Exercise 3: Even or Odd Checker ---")
check_num = int(input("Enter a whole number: "))
if check_num % 2 == 0:
    print(f"{check_num} is an EVEN number.")
else:
    print(f"{check_num} is an ODD number.")

# Exercise 4: Find the Largest of Three Numbers
print("\n--- Exercise 4: Largest of Three Numbers ---")
a = float(input("Enter number 1: "))
b = float(input("Enter number 2: "))
c = float(input("Enter number 3: "))
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print(f"The largest number is: {largest}")

# Exercise 5: Multiplication Table Using a for Loop
print("\n--- Exercise 5: Multiplication Table ---")
table_num = int(input("Enter a number to print its multiplication table: "))
for i in range(1, 11):
    print(f"{table_num} x {i} = {table_num * i}")

print("\nAll 5 exercises completed!")
