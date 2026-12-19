
import json

# 1. Student data
students = [
    {"name": "Rahul", "age": 21, "marks": 85},
    {"name": "Amit", "age": 22, "marks": 90},
    {"name": "Sneha", "age": 20, "marks": 88}
]

# 2. Write data into JSON
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("JSON data saved successfully.")

# 3. Read JSON data
with open("students.json", "r") as file:
    data = json.load(file)

print("\nStudent Records:")
for student in data:
    print(student)

# 4. Add a new student
data.append({
    "name": "Priya",
    "age": 21,
    "marks": 92
})

# 5. Update JSON file
with open("students.json", "w") as file:
    json.dump(data, file, indent=4)

print("\nNew student added successfully.")

# 6. Read updated JSON
with open("students.json", "r") as file:
    updated_data = json.load(file)

print("\nUpdated Student Records:")
for student in updated_data:
    print(
        f"Name: {student['name']}, "
        f"Age: {student['age']}, "
        f"Marks: {student['marks']}"
    )
