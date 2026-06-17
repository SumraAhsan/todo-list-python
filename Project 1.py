my_tasks = []

while True:
    print("\n--- MY TO-DO LIST ---")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        task = input("Enter the task: ")
        my_tasks.append(task)
        print(f"'{task}' has been added to your list.")

    elif choice == "2":
        if len(my_tasks) == 0:
            print("Your to-do list is empty.")
        else:
            print("\nYour Tasks:")
            for index, task in enumerate(my_tasks):
                print(f"{index + 1}. {task}")

    # Added confirmation step to prevent accidental exit
    elif choice == "3":
        confirm = input("Are you sure you want to exit? (yes/no): ")
        if confirm.lower() == "yes":
            print("Goodbye! Keep crushing those tasks.")
            break
        else:
            print("Going back to the menu...")

    else:
        print("Invalid choice, please enter 1, 2 or 3.")