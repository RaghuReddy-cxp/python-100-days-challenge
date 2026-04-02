#Employee management system using csv files

#create  file with header if not exists
import os
import csv
FILE_NAME = "employee.csv"
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["id","name","department","salary"])
#create - add  Employee
def add_employee():
    try:
        em_id = input("Enter employee id :")
        name  = input("Enter employee name:")
        department = input("Enter employee department:")
        salary = input("Enter employee salary:")
        with open(FILE_NAME, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([em_id, name, department, salary])
        print("Employee added successfully")
    except Exception  as e:
        print("Error:",e)

#read - view employeee
def view_employee():
    try:
        with open(FILE_NAME,'r') as f:
            reader = csv.reader(f)
            for row in reader:
                print(row)
        print()
    except FileNotFoundError:
        print("File not found")

#update - modify employee
def update_employee():
    try:
        emp_id = input("Enter employee id :")
        updated = []
        found = False
        with open(FILE_NAME, 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0] == emp_id:
                    found =True
                    print("Enter new details")
                    row[1] = input("new Name:")
                    row[2] = input("new Department:")
                    row[3] = input("new Salary:")
                updated.append(row)

        if found:
            with open(FILE_NAME, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerows(updated)
            print("Employee updated successfully")
        else:
            print("Employee not found")
    except Exception as e:
        print("Error:",e)

#delete - remove employee
def delete_employee():
    try:
        emp_id = input("Enter employee id:")
        updated = []
        found = False
        with open(FILE_NAME, 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0] != emp_id:
                    updated.append(row)
                else:
                    found = True
        if found:
            with open(FILE_NAME, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerows(updated)
            print("Employee deleted successfully")
        else:
            print("Employee not found")
    except Exception as e:
        print("Error:",e)

#invoke all functions by using conditional statements


