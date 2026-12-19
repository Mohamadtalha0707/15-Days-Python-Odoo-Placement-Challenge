
# Day 6: Python File Handling

# 1. Write to a file
with open("students.txt", "w") as file:
    file.write("Rahul - 85\n")
    file.write("Amit - 90\n")
    file.write("Sneha - 88\n")

print("Data written successfully.")

# 2. Read from a file
print("\nStudent Records:")
with open("students.txt", "r") as file:
    print(file.read())

# 3. Append data
with open("students.txt", "a") as file:
    file.write("Priya - 92\n")

print("New student added.")

# 4. Read line by line
print("\nUpdated Student Records:")
with open("students.txt", "r") as file:
    for line in file:
        print(line.strip())

# 5. Exception handling
try:
    with open("missing.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("\nError: File not found.")

except PermissionError:
    print("\nError: Permission denied.")

finally:
    print("File handling operation completed.")
