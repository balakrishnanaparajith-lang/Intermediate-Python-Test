class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def grade(self):
        return "Pass" if self.marks >= 40 else "Fail"

s1 = Student("Rahul", 75)
s2 = Student("Priya", 35)
print(s1.name, "->", s1.grade())
print(s2.name, "->", s2.grade())