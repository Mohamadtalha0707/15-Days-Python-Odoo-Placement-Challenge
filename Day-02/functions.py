
# Day 2 - Python Functions
# 15-Day Python & Odoo Placement Challenge


# 1. Basic function
def welcome():
    print("Welcome to Python Functions!")
    print("Day 2 of my placement preparation.")


welcome()


# 2. Function with parameters
def student_info(name, age):
    print("Name:", name)
    print("Age:", age)


student_info("Talha", 22)


# 3. Function using return
def square(number):
    return number ** 2


print("Square:", square(5))


# 4. Function returning multiple values
def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b
    return addition, subtraction, multiplication


add, sub, mul = calculate(20, 5)
print("Addition:", add)
print("Subtraction:", sub)
print("Multiplication:", mul)


# 5. Function with default arguments
def student_details(name, college="AMGOI"):
    print("Name:", name)
    print("College:", college)


student_details("Talha")
student_details("Rahul", "IIT Bombay")


# 6. Check positive, negative or zero
def check_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"


print(check_number(10))
print(check_number(-5))
print(check_number(0))


# 7. Function using *args
def multiply_numbers(*args):
    result = 1
    for num in args:
        result *= num
    return result


print("Multiplication:", multiply_numbers(2, 3, 4))


# 8. Function using **kwargs
def employee_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


employee_details(
    name="Talha",
    age=22,
    role="Python Developer",
    company="ABC Technologies"
)


# 9. Combining *args and **kwargs
def student_profile(*args, **kwargs):
    print("Skills:")
    for skill in args:
        print(skill)

    print("Student Details:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")


student_profile(
    "Python", "Odoo", "SQL",
    name="Talha",
    college="AMGOI",
    year=2026
)


# 10. Find largest number without using max()
def find_largest(*args):
    if not args:
        return "No numbers provided."

    largest = args[0]

    for num in args:
        if num > largest:
            largest = num

    return largest


print("Largest:", find_largest(12, 45, 7, 89, 23))


# 11. Calculate discount
def calculate_discount(price, discount):
    discount_amount = price * (discount / 100)
    final_price = price - discount_amount
    return final_price


print("Final Price:", calculate_discount(1000, 10))


# 12. Final challenge: Calculate bill
def calculate_bill(*prices, discount=0):
    if not prices:
        return "No items in the bill."

    total = sum(prices)
    discount_amount = total * (discount / 100)
    final_bill = total - discount_amount
    return final_bill


print("Bill:", calculate_bill(100, 200, 300, discount=10))
print("Empty Bill:", calculate_bill())
