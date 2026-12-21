
# Day 7 - Python Modules

# Importing built-in modules
import math
import random
import datetime

# Math module
number = 25
print("Square root:", math.sqrt(number))

# Random module
print("Random number:", random.randint(1, 100))

# Date and time module
today = datetime.date.today()
print("Today's date:", today)

# Using module aliases
import math as m

print("Power:", m.pow(2, 3))
