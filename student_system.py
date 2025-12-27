import datetime
import os

# Global list to store student records
students = []

# Function to add a student
def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter course: ")
    
    student = {
        "name": name,
        "age": age,
        "course": course,
        "time": str(datetime.datetime.now())
    }
    
    students.append(student)
    print(f"{name} added successfully!\n")

# Function to view all students
def view_students():
    if not students:
        print("No students found.\n")
        return
    
    print("Student Records:")
    for i, s in enumerate(students, start=1):
        print(f"{i}. Name: {s['name']}, Age: {s['age']}, Course: {s['course']}, Added: {s['time']}")
    print()  # Blank line

# Function to save students to a file
def save_students(filename="students.txt"):
    with open(filename, "w") as file:
        for s in students:
            file.write(f"{s['name']},{s['age']},{s['course']},{s['time']}\n")
    print("All students saved successfully!\n")

# Function to load students from a file
def load_students(filename="students.txt"):
    if not os.path.exists(filename):
        return
    
    with open(filename, "r") as file:
        for line in file:
            name, age, course, time = line.strip().split(",")
            student = {
                "name": name,
                "age": int(age),
                "course": course,
                "time": time
            }
            students.append(student)

# Main menu function
def main():
    load_students()  # Load students if file exists
    
    while True:
        print("=== Student Record System ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Save & Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            save_students()
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

# Run the program
if __name__ == "__main__":
    main()
