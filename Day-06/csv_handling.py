
import csv

# 1. Write student records to CSV
students = [
    ["Name", "Age", "Marks"],
    ["Rahul", 21, 85],
    ["Amit", 22, 90],
    ["Sneha", 20, 88]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

print("CSV data written successfully.")

# 2. Read student records
print("\nStudent Records:")

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

# 3. Append a new student
with open("students.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Priya", 21, 92])

print("\nNew student added successfully.")

# 4. Read using DictReader
print("\nUpdated Student Records:")

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for student in reader:
        print(
            f"Name: {student['Name']}, "
            f"Age: {student['Age']}, "
            f"Marks: {student['Marks']}"
        )
