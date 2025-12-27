class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        print(f'Task "{task}" added.')

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)
            print(f'Task "{task}" removed.')
        else:
            print(f'Task "{task}" not found.')

    def view_tasks(self):
        if not self.tasks:
            print("No tasks in the list.")
        else:
            print("To-Do List:")
            for idx, task in enumerate(self.tasks, start=1):
                print(f"{idx}. {task}")

    def save_tasks(self, filename="todo_list.txt"):
        with open(filename, "w") as file:
            for task in self.tasks:
                file.write(task + "\n") 
        print("Tasks saved successfully.")

    def load_tasks(self, filename="todo_list.txt"):
        try:
            with open(filename, "r") as file:
                self.tasks = [line.strip() for line in file.readlines()]
            print("Tasks loaded successfully.")
        except FileNotFoundError:
            print("No saved tasks found.")

def main():
    todo_list = TodoList()
    todo_list.load_tasks()

    while True:
        print("\nTo-Do List Menu:")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. View Tasks")
        print("4. Save Tasks")
        print("5. Load Tasks")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            task = input("Enter task: ")
            todo_list.add_task(task)
        elif choice == "2":
            task = input("Enter task to remove: ")
            todo_list.remove_task(task)
        elif choice == "3":
            todo_list.view_tasks()
        elif choice == "4":
            todo_list.save_tasks()
        elif choice == "5":
            todo_list.load_tasks()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()


