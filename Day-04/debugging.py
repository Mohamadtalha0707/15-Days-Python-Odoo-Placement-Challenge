
class Employee:
    company = "ABC"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee Name:", self.name)
        print("Employee Salary:", self.salary)
        print("Company:", self.company)


e = Employee("Rahul", 30000)
e.display()
