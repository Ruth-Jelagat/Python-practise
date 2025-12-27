students = []

def add_student():
    name = input("Enter name: ")
    age = input("Enter age: ")

    student = {
        "name": name,
        "age": age
    }

    students.append(student)
    print("Student added\n")

def view_students():
    if not students:
        print("No students yet\n")
        return

    for s in students:
        print(s)
    print()

def main():
    while True:
        print("1. Add student")
        print("2. View students")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("Goodbye")
            break
        else:
            print("Invalid choice\n")

main()
