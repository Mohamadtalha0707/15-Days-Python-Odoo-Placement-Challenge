
# Day 5 - Advanced Python OOP Interview Questions #

# 1. What is Composition in Python?
Composition is a strong "has-a" relationship where one class creates and owns another object inside itself.

Example: House and Rooms.

# 2. What is Aggregation? How is it different from Composition?
Aggregation is a weak "has-a" relationship where an object receives an existing object from outside. The child object can exist independently of the parent.

Example: Course and Student.

# 3. What is Operator Overloading?
Operator overloading allows standard operators like +, -, and == to work with user-defined objects using special methods.

# 4. What are Magic Methods?
Magic methods are special methods surrounded by double underscores, such as __init__, __str__, and __add__.

# 5. Difference between __str__() and __repr__()?

- __str__() returns a readable string for end users.
- __repr__() returns a detailed and unambiguous representation mainly for developers and debugging.
