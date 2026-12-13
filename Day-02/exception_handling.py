# Day 2 - Exception Handling

# Example 1: Handle invalid input and division by zero

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2
    print("Result:", result)

except ValueError:
    print("Please enter valid numbers.")

except ZeroDivisionError:
    print("Cannot divide by zero.")


# Example 2: Safe division using a function

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero."


print(safe_divide(20, 5))
print(safe_divide(20, 0))