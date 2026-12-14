
class Student:

    def __init__(self, name, college):
        self.name = name
        self.college = college

    def display(self):
        print("Student Name:", self.name)
        print("College:", self.college)


student1 = Student("Talha", "AMGOI")
student2 = Student("Rahul", "IIT Bombay")

student1.display()
print("----------------")
student2.display()
