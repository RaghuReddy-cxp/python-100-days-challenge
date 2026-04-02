#phone book using python
FILE_NAME = 'phonebook.txt'

def add_contact():
    try:
        name = input("Enter your name:").lower()
        phone = input("Enter your phone number:")
        with open(FILE_NAME,"a") as f:
            f.write(f"{name},{phone}\n")
        print("Contact added successfully")
    except FileNotFoundError:
        print("File not found")

def view_contact():
    try:
        with  open(FILE_NAME,'r') as f:
            print("\n Phone book contacts:")
            for line in f:
                if line not in f.readlines():
                    print("\n No contacts added yet!")
                name , phone = line.strip().split(',')
                print(f'Name : {name} - Phone : {phone}')
    except FileNotFoundError:
        print("File not found")
def search_contact():
    try:
        search = input("Enter name to search:").lower()
        found = False
        with open(FILE_NAME,'r') as f:
            for line in f:
                name, phone = line.strip().split(',')
                if name == search:
                    print(f"found : {name} - {phone}")
                    found = True
                    break
        if not found:
            print("No contacts found")
    except FileNotFoundError:
        print("File not found")
def update_contact():
    try:
        search_name = input("Enter name :").lower()
        updated = False
        lines =[]
        with open(FILE_NAME, 'r') as f:
            lines = f.readlines()
        with  open(FILE_NAME,'w') as f:
            for line in lines:
                name,phone = line.strip().split(',')
                if name == search_name:
                    new_phone = input("Enter new phone number:")
                    f.write(f"{name},{new_phone}\n")
                    print("Contact updated successfully")
                    updated = True
                else:
                    f.write(line)
        if not updated:
            print("No contacts found")
    except FileNotFoundError:
        print("File not found")

def delete_contact():
    try:
        search_name = input("Enter name:")
        deleted = False
        lines = []
        with open(FILE_NAME,'r') as f:
            lines = f.readlines()
        with open(FILE_NAME,'w') as f:
            for line in lines:
                name,phone = line.strip().split(',')
                if name != search_name:
                    f.write(line)
                else:
                    deleted = True
        if deleted:
            print("Contact deleted successfully")
        else:
            print("No contacts found")
    except FileNotFoundError:
        print("File not found")

def main():
    try:
        while True:
            print("\n📱 PHONEBOOK MENU")
            print("1. Add Contact")
            print("2. View Contacts")
            print("3. Search Contact")
            print("4. Update Contact")
            print("5. Delete Contact")
            print("6. Exit")

            choice = input("Enter your choice:")

            if choice == "1":
                add_contact()
            elif choice == "2":
                view_contact()
            elif choice == "3":
                search_contact()
            elif choice == "4":
                update_contact()
            elif choice == "5":
                delete_contact()
            elif choice == "6":
                print("Thank you for visiting  contact book.")
                exit(0)
            else:
                print("Invalid choice")
    except KeyboardInterrupt:
        print("Error:key board interrupt")


if __name__ == "__main__":
    main()

