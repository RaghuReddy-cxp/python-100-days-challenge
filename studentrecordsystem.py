#student records system file based
FILE ="student.txt"

def add_student():
    try:
        id = input("Enter student ID:")
        name = input("Enter student name:")
        age = input("Enter Student age:")
        gender = input("Enter gender:")
        course = input("Enter course:")
        branch  = input("Enter branch:")

        with open(FILE ,"a") as f:
            f.write(f"{id} {name} {age} {gender} {course} {branch}\n")
        print("Student added successfully")
    except Exception as e:
        print("Error:", e)

def view_student():
    try:
        with open(FILE, "r") as f:
            print("\n ID  Name   age  Course")
            print("-" * 25)
            for line in f:
                data = line.strip()
                if not line:
                    continue
                data = line.split(',')
                if len(data) !=6:
                    print("Skipping invalid record:", line)
                    continue
                id, name, age, gender, course, branch = data
                print(f"{id} {name} {age} {gender} {course} {branch}")
            print()
    except FileNotFoundError:
        print("No records found")


while True:
    print("1.Add student")
    print("2.view student")
    print("3.exit")

    choice = input("Enter your choice:")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_student()
    elif choice == '3':
        print("Exiting.....")
        break
    else:
        print("Invalid choice")
