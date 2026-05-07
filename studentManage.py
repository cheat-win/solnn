from abc import ABC, abstractmethod

# Interface for Attendance
class AttendanceInterface(ABC):

    @abstractmethod
    def attendance(self):
        pass


# Abstract Class
class Student(AttendanceInterface):

    college = "ABC College"      # Class Variable

    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    # Instance Method
    def display(self):
        print("Student Name :", self.name)
        print("Roll Number  :", self.roll)
        print("Marks        :", self.marks)

    # Abstract Method
    @abstractmethod
    def calculate_grade(self):
        pass

    # Interface Method
    def attendance(self):
        print("Attendance : 90%")

    # Class Method
    @classmethod
    def college_name(cls):
        print("College Name :", cls.college)

    # Static Method
    @staticmethod
    def welcome():
        print("Welcome to Student Management System")


# Child Class
class Result(Student):

    def calculate_grade(self):

        avg = sum(self.marks) / len(self.marks)

        print("Average Marks :", avg)

        if avg >= 75:
            print("Grade : A")
        elif avg >= 60:
            print("Grade : B")
        elif avg >= 40:
            print("Grade : C")
        else:
            print("Grade : Fail")


# Main Program
s1 = Result("Shreyas", 101, [85, 78, 90])

# Static Method
Result.welcome()

# Class Method
Result.college_name()

# Instance Method
s1.display()

# Interface Method
s1.attendance()

# Abstract Method Implementation
s1.calculate_grade()