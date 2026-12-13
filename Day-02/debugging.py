# Day 2 - Debugging Solutions

# Exercise 1: Correct return
def calculate_square(n):
    return n * n

print("Square:", calculate_square(5))


# Exercise 2: Correct exception handling
try:
    number = int("abc")
except ValueError:
    print("Invalid input.")


# Exercise 3: Handle empty arguments
def calculate_average(*numbers):
    if not numbers:
        return "No numbers provided."

    return sum(numbers) / len(numbers)


print("Average:", calculate_average(10, 20, 30))
print(calculate_average())