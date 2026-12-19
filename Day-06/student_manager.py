
import json
import os

FILE_NAME = "student_records.json"


def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Error reading student records.")
        return []


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    if any(s["name"].lower() == name.lower() for s in students):
        print("Student already exists.")
        return

    try:
        age = int(input("Enter age: "))
        marks = float(input("Enter marks: "))

        if age <= 0 or not 0 <= marks <= 100:
            print("Enter a valid age and marks (0-100).")
            return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    students.append({
        "name": name,
        "age": age,
        "marks": marks
    })

    save_students(students)
    print("Student added successfully.")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")

    for student in students:
        print(
            f"Name: {student['name']} | "
            f"Age: {student['age']} | "
            f"Marks: {student['marks']}"
        )


def search_student(students):
    name = input("Enter student name to search: ").strip()

    for student in students:
        if student["name"].lower() == name.lower():
            print("\nStudent found:")
            print(student)
            return

    print("Student not found.")


def delete_student(students):
    name = input("Enter student name to delete: ").strip()

    for student in students:
        if student["name"].lower() == name.lower():
            students.remove(student)
            save_students(students)
            print("Student deleted successfully.")
            return

    print("Student not found.")


def calculate_average(students):
    if not students:
        print("No records available to calculate average.")
        return

    average = sum(s["marks"] for s in students) / len(students)

    print(f"Average marks: {average:.2f}")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT RECORD MANAGER =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Calculate Average Marks")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            delete_student(students)

        elif choice == "5":
            calculate_average(students)

        elif choice == "6":
            print("Thank you for using Student Record Manager!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
