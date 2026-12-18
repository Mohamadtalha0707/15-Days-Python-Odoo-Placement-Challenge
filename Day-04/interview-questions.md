
# Day 4 - Advanced Python OOP Interview Questions #

# 1. What is Abstraction in Python?

Abstraction means hiding complex internal implementation details and showing only the essential features of an object. It focuses on what an object does rather than how it does it.

# 2. What is an Abstract Class?

An abstract class is a blueprint class that inherits from ABC. It cannot be instantiated directly if it contains abstract methods. Child classes must implement the abstract methods.

# 3. Difference between @classmethod and @staticmethod?

- @classmethod takes `cls` as its first parameter and can access or modify class-level variables.
- @staticmethod takes neither `self` nor `cls`. It works like a regular utility function inside a class.

# 4. What is Method Overriding?

Method overriding means defining a method in a child class with the same name as a method in its parent class to customize or replace the parent's behavior.

# 5. What is the Purpose of @property?

The @property decorator allows us to access a method like a regular attribute without using parentheses. It also supports getters, setters, and validation.
