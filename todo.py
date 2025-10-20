
# To-Do List Manager

tasks = []  # empty list to store tasks

print("📝 Welcome to the To-Do List Manager!")
print("Options: add | view | remove | exit")

while True:
    choice = input("\nEnter your choice: ").lower()

    # Add a task
    if choice == "add":
        task = input("Enter a task to add: ")
        if task.strip() == "":
            print("⚠️ Task cannot be empty!")
            continue  # skip back to the menu
        tasks.append(task)
        print(f"✅ '{task}' added to your to-do list.")

    # View all tasks
    elif choice == "view":
        if not tasks:
            print("📭 No tasks in your list.")
        else:
            print("\n🧾 Your To-Do List:")
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")

    # Remove a task
    elif choice == "remove":
        if not tasks:
            print("⚠️ Your to-do list is empty.")
            continue
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t}")
        try:
            num = int(input("Enter the task number to remove: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"❌ '{removed}' has been removed.")
            else:
                print("⚠️ Invalid task number.")
        except ValueError:
            print("⚠️ Please enter a valid number.")

    # Exit program
    elif choice == "exit":
        print("👋 Exiting the To-Do List Manager...")
        break

    # Invalid choice
    else:
        print("❓ Invalid choice! Please choose add, view, remove, or exit.")

else:
    print("✅ Program ended successfully.")

# # Triangle Pattern Generator

# # Step 1: Get number of rows from user
# rows = int(input("Enter the number of rows: "))

# # Step 2: Generate the triangle pattern using loops
# for i in range(1, rows + 1):
#     for j in range(1, i + 1):
#         print("*", end=" ")  # print stars with space
#     print()  # move to next line after each row

