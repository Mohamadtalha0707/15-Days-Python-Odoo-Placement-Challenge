
from abc import ABC, abstractmethod
import math


class Shape(ABC):
    shape_count = 0

    def __init__(self):
        Shape.shape_count += 1

    @abstractmethod
    def area(self):
        pass

    @classmethod
    def get_shape_count(cls):
        return cls.shape_count

    @staticmethod
    def welcome():
        print("Welcome to Shape Calculator!")


class Rectangle(Shape):
    def __init__(self, l, b):
        super().__init__()
        self.l = l
        self.b = b

    def area(self):
        return self.l * self.b


class Circle(Shape):
    def __init__(self, r):
        super().__init__()
        self.r = r

    def area(self):
        return math.pi * self.r * self.r


Shape.welcome()

r = Rectangle(5, 4)
c = Circle(3)

print("Rectangle area:", r.area())
print("Circle area:", round(c.area(), 2))
print("Total shapes:", Shape.get_shape_count())
