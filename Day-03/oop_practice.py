
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)

        if salary > 0:
            self.__salary = salary
        else:
            self.__salary = 0

    def update_salary(self, new_salary):
        if new_salary > 0:
            self.__salary = new_salary
            print(f"Salary updated to {self.__salary}")
        else:
            print("Invalid salary. Enter a positive value.")

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Salary:", self.__salary)


# Create employee object
emp1 = Employee("Talha", 22, 50000)

# Display employee details
emp1.display()

print("----------------")

# Update salary
emp1.update_salary(60000)
emp1.update_salary(-5000)

print("----------------")

# Display updated details
emp1.display()
