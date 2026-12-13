
# Day 1 - Python Problem Solving

# Problem 1: Basic Calculator

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

addition = a + b
subtraction = a - b
multiplication = a * b

print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)

if b == 0:
    print("Division is not possible because the second number is zero.")
else:
    division = a / b
    print("Division:", division)


# Problem 2: Even or Odd

num = int(input("Enter a number: "))

if num % 2 == 0:
    print(f"{num} is Even.")
else:
    print(f"{num} is Odd.")


# Problem 3: Positive, Negative or Zero

num = float(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# Problem 4: Largest of Two Numbers

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

if num1 > num2:
    print(f"{num1} is larger than {num2}.")
elif num2 > num1:
    print(f"{num2} is larger than {num1}.")
else:
    print("Both numbers are equal.")


# Problem 5: Multiplication Table

n = int(input("Enter a number: "))

i = 1

while i <= 10:
    print(f"{n} x {i} = {n * i}")
    i += 1
