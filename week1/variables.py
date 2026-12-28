# variables.py
# Week 1: Variables and Basic Data Types
# Google Cloud AI Hackathon - Domain 1: AI & Data Intelligence

# A variable is a name that stores a value in memory.
# Python automatically detects the data type based on the value you assign.

# 1. String (str) - stores text inside quotes
project_name = "AI Data Tracker"
domain = "AI & Data Intelligence"

# 2. Integer (int) - stores whole numbers (no decimal point)
week_number = 1
total_participants = 150
dataset_rows = 5000

# 3. Float (float) - stores numbers with decimal points
target_accuracy = 92.5
hours_per_day = 2.5

# 4. Boolean (bool) - stores True or False values
is_beginner_friendly = True
uses_external_libraries = False

# Display the stored values using print()
print("=== Project Details ===")
print("Project Name:", project_name)
print("Domain:", domain)
print("Week Number:", week_number)
print("Total Participants:", total_participants)
print("Dataset Rows:", dataset_rows)
print("Target Accuracy (%):", target_accuracy)
print("Study Hours per Day:", hours_per_day)
print("Beginner Friendly:", is_beginner_friendly)
print("Uses External Libraries:", uses_external_libraries)

# Use type() to check the data type of each variable
print("\n=== Data Types ===")
print("type(project_name):", type(project_name))
print("type(week_number):", type(week_number))
print("type(target_accuracy):", type(target_accuracy))
print("type(is_beginner_friendly):", type(is_beginner_friendly))

# Updating (reassigning) a variable's value
dataset_rows = dataset_rows + 500
print("\nUpdated Dataset Rows:", dataset_rows)
