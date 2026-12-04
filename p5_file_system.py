# P5:File System
# Each student is saved as one line: id,name,course,average

students = []   # list of students; each student is a list [id, name, course, average]


def load_students():
    # Read the records from students.txt
    try:
        with open("students.txt", "r") as file:
            for line in file:
                line = line.strip()
                if line != "":
                    parts = line.split(",")
                    students.append(parts)
    except FileNotFoundError:
        print("students.txt not found. Starting with an empty list.")


def save_all():
    # Write all records to the file (overwrites the old content)
    with open("students.txt", "w") as file:
        for s in students:
            file.write(s[0] + "," + s[1] + "," + s[2] + "," + s[3] + "\n")


def ask_average():
    # Keep asking until the user types a valid number
    while True:
        try:
            avg = float(input("General average: "))
            return str(avg)
        except ValueError:
            print("Invalid! Numbers only.")


def add_student():
    student_id = input("Student ID: ")
    name = input("Full name: ")
    course = input("Course/Section: ")
    average = ask_average()

    students.append([student_id, name, course, average])

    # Append mode: adds the new record at the end of the file
    with open("students.txt", "a") as file:
        file.write(student_id + "," + name + "," + course + "," + average + "\n")
    print("Student added and saved!")


def display_all():
    if len(students) == 0:
        print("No records yet.")
    else:
        for s in students:
            print("ID:", s[0], "| Name:", s[1], "| Course:", s[2], "| Average:", s[3])


def search_student():
    student_id = input("Enter ID to search: ")
    for s in students:
        if s[0] == student_id:
            print("Found!")
            print("ID:", s[0])
            print("Name:", s[1])
            print("Course:", s[2])
            print("Average:", s[3])
            return
    print("Student not found.")


def update_student():
    student_id = input("Enter ID to update: ")
    for s in students:
        if s[0] == student_id:
            s[1] = input("New full name: ")
            s[2] = input("New course/section: ")
            s[3] = ask_average()
            save_all()
            print("Record updated and saved!")
            return
    print("Student not found.")


# Main program
load_students()

while True:
    print("\n--- Student Information System ---")
    print("1. Add student")
    print("2. Display all")
    print("3. Search by ID")
    print("4. Update student")
    print("5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_all()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")