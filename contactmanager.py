#contact manager using python
FILE = "contacts.txt"
#add contacts
def create_contact():
    try:
        name = input("Enter name:")
        phone = input("Enter phone number:")
        mail = input("Enter mail address:")
        with open(FILE, "a") as f:
            f.write(f"{name},{phone},{mail}\n")
        print("Contact added")
    except FileNotFoundError:
        print("File not found")

#view contacts
def  view_contacts():
    try:
        with open(FILE,"r") as f:
            data = f.readlines()
            if not data:
                print("No contacts found")
                return
            print("Contactslist".center(50,'-'))
            for line in data:
                name,phone,mail = line.strip().split(',')
                print(f"Name :{name} \n phone:{phone}\n mail:{mail}")
            print()
    except FileNotFoundError:
        print("File not found")

#search contacts
def search_contacts():
    try:
        contact_name = input("Enter name:")
        with open(FILE,"r") as f:
            data = f.readlines()
            if not data:
                print("No contact found")
            for line in data:
                name,phone,mail = line.strip().split(',')
                if name.lower() == contact_name.lower():
                    print(f"Name:{name} \n phone:{phone}\n mail:{mail}")
                    return
            print(f"No contact with this name :{contact_name}")
    except FileNotFoundError:
        print("File not found")
#function to delete a contact from the book
def delete_contact():
    try:
        contact_name = input("Enter name:")
        contacts =[]
        found = False
        with open(FILE,"r") as f:
            contacts = f.readlines()
            if not contacts:
                print("No contact found")
        with open(FILE,"w") as f:
            for contact in  contacts:
                name,phone,mail = contact.strip().split(',')
                if contact_name.lower() not in name.lower():
                    f.write(contact)
                else:
                    found = True
        if found:
            print("Contact deleted")
        else:
            print("Contact not found")
    except FileNotFoundError:
        print("File not found")


#invoke all the functions for working
#write the main function and call by using choices




