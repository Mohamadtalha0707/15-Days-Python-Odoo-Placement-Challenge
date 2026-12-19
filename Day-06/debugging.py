import json

students = [
    {"name": "Rahul", "marks": 85},
    {"name": "Amit", "marks": 90},
    {"name": "Sneha", "marks": 88}
]

# Fix 1: Use "w" (write) or "a" (append) mode instead of "r"
with open("debug_students.txt", "w") as file:
    file.write("Priya - 92\n")

# Fix 2: Use json.load() to read from a file instead of json.dump()
with open("students.json", "r") as file:
    data = json.load(file)

# Fix 3: Use += to accumulate the sum instead of overwriting it
total = 0
for student in students:
    total += student["marks"]

average = total / len(students)
print("Average Marks:", average)
