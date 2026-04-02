#To - Do - List Application  using python
to_do_list = [] # list to store the tasks
# add task
def Add_task():
    try:
        task = input("Enter task:")
        to_do_list.append({
            "task": task,
            "status":"Pending"
        })
        print("Task  Added successfully")
    except Exception as e:
        print("Error:", e)

#view task
def view_tasks():
    if not to_do_list:
        print("No tasks available")
        return
    print("\n -------TO-DO-LIST--------")
    for i , task in enumerate(to_do_list,start=1):
        print(f"{i}.{task['task']} - {task['status']}")

#delete task
def delete_task():
    try:
        view_tasks()
        if not to_do_list:
            return
        index = int(input("Enter task number to delete:"))

        if 1 <= index <=len(to_do_list):
            removed = to_do_list.pop(index - 1)
            print(f"Task '{removed['task']}' deleted")
        else:
            print("Task not found")
    except ValueError:
        print("Invalid input")

def main():
    try:
        while True:
            print("\n --- To -Do - List Menu ------")
            print("1.Add task")
            print("2.View tasks")
            print("3.Delete task")
            print("4.Exit")

            choice =  input("Enter choice:")

            if choice == "1":
                Add_task()
            elif choice == "2":
                view_tasks()
            elif choice == "3":
                delete_task()
            elif choice == "4":
                print("Exiting")
                break
            else:
                print("Invalid input")
    except KeyboardInterrupt:
        print("Exiting")

if __name__ == "__main__":
    main()