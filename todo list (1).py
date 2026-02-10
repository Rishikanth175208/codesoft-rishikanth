def main():
    tasks = []
    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add Task\n2. View Tasks\n3. Update Task\n4. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            item = input("Enter the task: ")
            tasks.append({"task": item, "done": False})
        elif choice == '2':
            for idx, t in enumerate(tasks):
                status = "✔" if t["done"] else "✘"
                print(f"{idx + 1}. {t['task']} [{status}]")
        elif choice == '3':
            idx = int(input("Enter task number to toggle status: ")) - 1
            if 0 <= idx < len(tasks):
                tasks[idx]["done"] = not tasks[idx]["done"]
        elif choice == '4':
            break

if __name__ == "__main__":
    main()