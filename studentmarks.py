#Students marks and grade system

students = []  # a list to store the students in a dictionary

# create student identification  or  new student creation
def create_student(id , name , marks):
    try:
        for student in students:
            if student['id'] == id:
                    print(f"This ID {id} is already exist !")
                    return
        students.append({"id" : id ,       # append the student through  dictionary
                        "name": name,
                        "marks" : marks})
        print(f"Student created with {name} and {id} successfully")
    except Exception as e:
        print("Error : ",e)

def delete_student(id): # delete a student from the list
    try:
        for student in students:
            if student['id'] == id:
                students.remove(student)
                print(f"Student removed successfully with id {id}")
                return
            else:
                print(f"Student not found with this ID {id}")
    except Exception as e:
        print("Error:" , e)


def update_student(id , new_name , new_marks): #update a student in the list
    try:
        for student in students:
            if student['id'] == id:
                student['name'] = new_name
                student['marks'] = new_marks
                print(f"student updated successfully with name {new_name} and {new_marks}")
                return
            else:
                print(f"Student not found with this ID {id}")

    except Exception as e:
        print("Error:", e)

def search_student(id): # searching  student in the list
    try:
        for student in students:
            if student['id'] == id:
                print("Student found with this details \n")
                print(student)
                return
            else:
                print(f"Student not found with this id : {id}")
    except Exception as e:
        print("Error:",e)


def grades_single_student(id, marks): # checking grade for a single student
    try:
        for student in students:
            if student['id'] == id:
                m = student['marks']
                if m >= 90:
                    print("grade A")
                elif m >=80:
                    print("grade B")
                elif m >=70:
                    print("grade c")
                elif m >=60:
                    print("grade D")
                elif m >= 50:
                    print("grade E")
                elif m <= 40:
                    print("fail")
                else:
                    print("invalid marks ")
                    return
            else:
                print(f"Student not found with this ID {id}")
    except Exception as e:
        print("Error:" ,e)


def list_all_students():#list of all students
    try:
        if not students:
            print("no students found!")
            return
        for student in students:
            print(student)
    except Exception as e:
        print("Error:" ,e)
def top_rankers(): #top ranker in the list
    try:
        if not students:
            print("No students available")
            return
        topper = max(students , key = lambda x : x['marks'])
        print(topper)
    except Exception as e:
        print("Error:" , e)


def main(): #main function
    try:
        while True:
            print("1.create student")
            print("2.delete student")
            print("3.update student")
            print("4.search student")
            print("5.grade for single  student")
            print("6.list of  students")
            print("7.Top ranker")
            print("8.Exit")

            choice = int(input("Enter your choice :"))

            if choice == 1:
                id = int(input("Enter Student id:"))
                name = input("Enter Student name :")
                marks =int(input("Enter student marks:"))
                create_student(id, name , marks)
            elif choice == 2:
                id = int(input("Enter student id :"))
                delete_student(id)
            elif choice == 3:
                id = int(input("Enter student ID:"))
                new_name = input("Enter new Name :")
                new_marks = int(input("Enter New marks:"))
                update_student(id, new_name , new_marks)
            elif choice == 4:
                id = int(input("Enter ID to search:"))
                search_student(id)
            elif choice == 5:
                id = int(input("Enter Student ID:"))
                marks = int(input("Student marks:"))
                grades_single_student(id,marks)
            elif choice == 6:
                list_all_students()
            elif choice == 7:
                top_rankers()
            elif choice == 8:
                print("Exiting the management ")
                exit(0)
            elif choice == "":
                print("choice another choice")
            else:
                print("print invalid choice")
    except  Exception as e:
        print("Error:" ,e)

if __name__ == "__main__": # if the filename is equal to main function then it executes
    main()