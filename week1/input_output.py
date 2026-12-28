# input_output.py
# Week 1: input(), print(), and Type Conversion
# Google Cloud AI Hackathon - Domain 1: AI & Data Intelligence

# input() always reads user input as a string (text).
print("=== Hackathon Participant Profile ===")

name = input("Enter your name: ")
city = input("Enter your city: ")

# To do math with user input, convert the string to int or float.
age_text = input("Enter your age: ")
age = int(age_text)  # Converts string to integer (whole number)

hours_text = input("How many hours do you study Python per day? ")
study_hours = float(hours_text)  # Converts string to float (decimal number)

# Perform simple calculations with the converted numbers
next_year_age = age + 1
weekly_hours = study_hours * 7

# Print formatted output using f-strings (f"...")
print("\n=== Summary ===")
print(f"Hello, {name} from {city}!")
print(f"Current Age: {age} (Next year you will be {next_year_age}.)")
print(f"Daily Study Hours: {study_hours}")
print(f"Weekly Study Hours: {weekly_hours:.1f}")

# Convert a number back to a string using str() when needed
message = "Keep learning! Week " + str(1) + " is a great start."
print(message)

# Check types after conversion
print("\n=== Types After Conversion ===")
print("type(name):", type(name))
print("type(age):", type(age))
print("type(study_hours):", type(study_hours))
