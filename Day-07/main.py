
# Importing our custom module

import calculator

num1 = 20
num2 = 10

print("Addition:", calculator.add(num1, num2))
print("Subtraction:", calculator.subtract(num1, num2))
print("Multiplication:", calculator.multiply(num1, num2))
print("Division:", calculator.divide(num1, num2))
print("Division by zero:", calculator.divide(num1, 0))
