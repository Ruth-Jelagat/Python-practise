class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}, Course: {self.course}")

def save_to_file(self, filename="students.txt"):
    with open(filename, "w") as file:
        for student in self.students:
            file.write(f"{student.name},{student.age},{student.course}\n")
    print("Students saved successfully!\n")

def load_from_file(self, filename="students.txt"):
    try:
        with open(filename, "r") as file:
            for line in file:
                name, age, course = line.strip().split(",")
                student = Student(name, age, course)
                self.students.append(student)
    except FileNotFoundError:
        pass

def delete_student(self):
    name = input("Enter name to delete: ")

    for student in self.students:
        if student.name == name:
            self.students.remove(student)
            print("Student deleted!\n")
            return

    print("Student not found.\n")

def update_student(self):
    name = input("Enter student name to update: ")

    for student in self.students:
        if student.name == name:
            student.age = input("New age: ")
            student.course = input("New course: ")
            print("Student updated!\n")
            return

    print("Student not found.\n")


class StudentSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        name = input("Enter name: ")
        age = input("Enter age: ")
        course = input("Enter course: ")

        student = Student(name, age, course)
        self.students.append(student)

        print("Student added successfully!\n")

    def view_students(self):
        if not self.students:
            print("No students found.\n")
            return

        for student in self.students:
            student.display()
        print()

    def run(self):
        while True:
            print("=== Student Record System ===")
            print("1. Add Student")
            print("2. View Students")
            print("3. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_students()
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid choice\n")


# START PROGRAM
system = StudentSystem()
system.run()
