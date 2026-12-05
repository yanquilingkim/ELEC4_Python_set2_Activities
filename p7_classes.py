# P7: Student Management System with Classes

class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display(self):
        print(self.code, "-", self.title)

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0           # private attribute
        self.set_grade(grade)

    # Method to read the private grade
    def get_grade(self):
        return self.__grade

    # Method to change the private grade (rejects invalid values)
    def set_grade(self, new_grade):
        if new_grade >= 0 and new_grade <= 100:
            self.__grade = new_grade
        else:
            print("Invalid grade! Must be from 0 to 100.")

    def display(self):
        print("ID:", self.student_id, "| Name:", self.name, "| Grade:", self.__grade)

    def update_info(self, new_name, new_grade):
        self.name = new_name
        self.set_grade(new_grade)

class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []     # list of Student objects
        self.subjects = []     # list of Subject objects

    def add_student(self, student):
        self.students.append(student)

    def add_subject(self, subject):
        self.subjects.append(subject)

    def list_all(self):
        print("\n=== Section", self.section_name, "===")
        print("Subjects:")
        for sub in self.subjects:
            sub.display()
        print("Students:")
        for st in self.students:
            st.display()

# Main program
s1 = Student("2026-001", "Rene Baterbonia", 88)
s2 = Student("2026-002", "Kyrie Irving", 92)
s3 = Student("2026-003", "Paul George", 85)

section = Section("BSIT 1-A")
section.add_subject(Subject("IT101", "Intro to Computing"))
section.add_subject(Subject("IT102", "Programming 1"))
section.add_student(s1)
section.add_student(s2)
section.add_student(s3)

print("--- Before update ---")
section.list_all()

# Update one student
s2.update_info("Kyrie Irving", 95)

# Test invalid grade (should be rejected)
s1.set_grade(150)

# Read the private grade using the method
print("\nRene's grade:", s1.get_grade())

print("\n--- After update ---")
section.list_all()

