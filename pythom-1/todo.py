tasks = []

while True:
    print("\n--- TO DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("✅ Task added")

    elif choice == "2":
        if len(tasks) == 0:
            print("📭 No tasks found")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

    elif choice == "3":
        if len(tasks) == 0:
            print("📭 No tasks to remove")
        else:
            task_no = int(input("Enter task number to remove: "))
            tasks.pop(task_no - 1)
            print("❌ Task removed")

    elif choice == "4":
        print("👋 Exiting To-Do List")
        break

    else:
        print("❌ Invalid choice")
