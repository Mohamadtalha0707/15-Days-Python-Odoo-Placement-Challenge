class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"Student: {self.name}, Marks: {self.marks}"

    def __add__(self, other):
        return self.marks + other.marks

    def __eq__(self, other):
        return self.marks == other.marks


class Course:
    
    def __init__(self, course_name, student):
        self.course_name = course_name
        self.student = student

    def show_student(self):
        print(f"Course Student: {self.student.name}")


class School:
    
    def __init__(self, school_name, course_name, student):
        self.school_name = school_name
        self.course = Course(course_name, student)

    def display_course_info(self):
        self.course.show_student()


s1 = Student("Rahul", 85)
s2 = Student("Amit", 90)

print(s1)
print(s2)
print("Total Marks:", s1 + s2)
print("Are marks equal?", s1 == s2)

school = School("ABC High School", "Python OOP", s1)
school.display_course_info()