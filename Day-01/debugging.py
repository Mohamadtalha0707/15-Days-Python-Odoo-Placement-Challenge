
# Day 1 - Python Debugging Exercises

# Total Exercises: 5 #


# Exercise 1: Syntax Error
# Bug: Missing closing parenthesis in the input() statement.
# Correction: Added the missing closing parenthesis.

num = int(input("Enter a number: "))

if num > 0:
    print("Positive")
else:
    print("Negative or Zero")


# Exercise 2: Assignment vs Comparison
# Bug: Used = instead of == in the if condition.
# Correction: Used == to compare two values.

num = 10

if num == 10:
    print("Number is 10")
else:
    print("Number is not 10")


# Exercise 3: Indentation Error
# Bug: The print statements were not indented inside if and else.
# Correction: Added proper indentation to define code blocks.

age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")


# Exercise 4: Infinite Loop
# Bug: Missing increment statement caused an infinite loop.
# Correction: Added i += 1 to increase the counter after each iteration.

i = 1

while i <= 5:
    print(i)
    i += 1


# Exercise 5: Incorrect Arithmetic Operator
# Bug: Used subtraction (-) instead of addition (+).
# Correction: Replaced the incorrect operator with the addition operator.

num1 = 10
num2 = 5

addition = num1 + num2

print("Addition:", addition)


# End of Day 1 Debugging Exercises #
