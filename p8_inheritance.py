# P8: Inheritance and Polymorphism

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hi, I'm", self.name, "and I'm", self.age, "years old.")


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        print("Hello! I'm", self.name, "and I'm a", self.course, "student.")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print("Good day! I'm Prof.", self.name, "and I teach", self.subject + ".")


# Put different objects in one list
people = [
    Person("Ana Lopez", 30),
    Student("Allen Dela Cruz", 19, "BSIT"),
    Teacher("Carlo Mendoza", 40, "Python"),
    Student("Jake Santos", 18, "BSCS"),
]

# Polymorphism: same method call, different output
for p in people:
    p.introduce()


# EXPLANATION:
# This program shows inheritance because Student and Teacher get the name and
# age from the parent class Person by using super().__init__(). Each child class
# also adds its own attribute, like course for Student and subject for Teacher.
# It shows polymorphism because all the objects are in one list and introduce()
# is called on each one, but each class gives a different output because it
# overrides introduce().