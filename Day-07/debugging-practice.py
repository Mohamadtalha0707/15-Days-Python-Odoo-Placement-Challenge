
def calculate_average(numbers):
    total = 0

    for number in numbers:
        total = total + number

    average = total / len(numbers)

    return average


marks = [80, 75, 90, 85]

result = calculate_average(marks)

print("Average marks:", result)

student_name = "Talha"
print("Student name:", student_name)
