#noteapp using python
import os
FILE = "noteapp.txt"

def add_note():
    try:
        note = input("Enter your note:")
        with open(FILE , 'a') as f:
            f.write(note + '\n')
        print("Note added successfully")
    except FileNotFoundError:
        print("An error has occured")

def view_note():
    try:
        if not os.path.exists(FILE):
            print("File doesn't exists")
            return
        with open(FILE, 'r') as f:
            read = f.readlines()
            if not read:
                print("No such notes are available")
            else:
                print("your notes".center(80, '-'))
                for i , line in enumerate(read,start = 1):
                    print(f"{i}.{line.strip()}")
    except FileNotFoundError:
        print("File doesn't exists")

def delete_note():
    try:
        delete_note = input("Enter your note you want to delete:")
        notes = []
        found = False
        if os.path.exists(FILE):
            print("No such file exists")
            return
        with open(FILE, 'r') as f:
            read = f.readlines()
            if not read:
                print("No such notes are available")
            else:
                for line in read:
                    if line != delete_note:
                        notes.append(line)
                        found = True
        if found:
            with open(FILE, 'w') as f:
                f.writelines(notes)
            print("Note deleted successfully")
        else:
            print("No such notes are available")
    except FileNotFoundError:
        print("File doesn't exists")

def delete_all_notes():
    try:
        if os.path.exists(FILE):
            open(FILE, 'w').close()
            print("All notes are deleted ")
        else:
            print("No such file exists")
    except FileNotFoundError:
        print("File doesn't exists")


#to invoke all the functions we need to add  a menu bar
#use  conditional statements to implement the working of all functions


