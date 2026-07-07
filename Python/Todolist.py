tasks = []
while True:
    print("\n --- To-Do List Menu ---")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Exit")
    print("4. Delete a task")
    
    choice = input("Select an option (1-3): ")
    
    if choice == "1":
        new_task = input("Enter the new task: ")
        tasks.append(new_task)
        print("Task added successfully")
    elif choice == "2":
        print("\nYour current tasks:")
        for task in tasks:
            print("- " + task) 
    elif choice == "3":
        print("GoodBye!")  
        break   
    elif choice == "4":
        task_to_remove = input("Enter the exact name of the task to delete: ")
        if task_to_remove in tasks:
            tasks.remove(task_to_remove)
            print("Task removed successfully!")
        else:
            print("Error: That task does not exist in your list.")
    
    else:
        print("Invalid choice. Please try again.")