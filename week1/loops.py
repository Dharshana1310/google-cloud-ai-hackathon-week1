# loops.py
# Week 1: for Loops, while Loops, and range()
# Google Cloud AI Hackathon - Domain 1: AI & Data Intelligence

# 1. for loop with range(stop)
# range(5) produces numbers: 0, 1, 2, 3, 4
print("=== 1. Counting with range(5) ===")
for i in range(5):
    print("Index:", i)

# 2. for loop with range(start, stop)
# range(1, 6) produces numbers: 1, 2, 3, 4, 5
print("\n=== 2. Counting from 1 to 5 ===")
for number in range(1, 6):
    print("Record number:", number)

# 3. for loop with range(start, stop, step)
# range(2, 11, 2) produces even numbers: 2, 4, 6, 8, 10
print("\n=== 3. Even Numbers from 2 to 10 ===")
for even in range(2, 11, 2):
    print(even)

# 4. Looping through a list of items
print("\n=== 4. Week 1 Topics ===")
topics = ["Variables", "Input/Output", "Conditions", "Loops"]
for topic in topics:
    print("- Learning:", topic)

# 5. while loop
# A while loop keeps running as long as the condition is True.
print("\n=== 5. Countdown with while Loop ===")
count = 5
while count > 0:
    print("Countdown:", count)
    count = count - 1  # Update the variable so the loop stops
print("Blast off! Week 1 loop demo complete.")

# 6. Using a loop to calculate a sum
print("\n=== 6. Sum of Numbers from 1 to N ===")
n = int(input("Enter a positive whole number N: "))
total = 0

for value in range(1, n + 1):
    total = total + value

print(f"The sum of numbers from 1 to {n} is: {total}")
