# conditions.py
# Week 1: if, elif, else and Comparison Operators
# Google Cloud AI Hackathon - Domain 1: AI & Data Intelligence

# Common comparison operators in Python:
# == (equal to), != (not equal to)
# >  (greater than), <  (less than)
# >= (greater than or equal to), <= (less than or equal to)

print("=== Data Quality & Score Checker ===")

# Get a data quality score from 0 to 100
score = float(input("Enter your data quality score (0 to 100): "))

# Use if, elif, and else to make decisions based on conditions
if score < 0 or score > 100:
    print("Invalid score. Please enter a number between 0 and 100.")
elif score >= 90:
    print("Status: Excellent data quality!")
elif score >= 75:
    print("Status: Good data quality.")
elif score >= 50:
    print("Status: Average data quality. Some cleaning is recommended.")
else:
    print("Status: Low data quality. Please review your dataset.")

# Compare two numbers using comparison operators
print("\n=== Compare Two Dataset Sizes ===")
dataset_a = int(input("Enter number of rows in Dataset A: "))
dataset_b = int(input("Enter number of rows in Dataset B: "))

if dataset_a > dataset_b:
    print("Dataset A is larger than Dataset B.")
elif dataset_a < dataset_b:
    print("Dataset B is larger than Dataset A.")
else:
    print("Dataset A and Dataset B have the same number of rows.")

# Simple equality check with strings
ready = input("\nAre you ready for Week 2? (yes/no): ").strip().lower()
if ready == "yes":
    print("Awesome! Keep up the great work.")
else:
    print("No worries! Practice the Week 1 exercises again.")
