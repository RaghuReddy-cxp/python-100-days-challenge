#library management using python
FILE_NAME = "library.txt"
#create a book or add book k
def add_book():
    try:
        book_id = input("Enter book id:")
        name = input("Enter book name:")
        author = input("Enter book author:")
        qnty = input("Enter book quantity:")
        with open(FILE_NAME, 'a') as f:
            f.write(f"{book_id},{name},{author},{qnty}\n")
        print("Book added successfully")
    except Exception as e:
        print("Error:",e)
#view all books
def view_book():
    try:
        with open(FILE_NAME, 'r') as f:
            data = f.readlines()

            if not data:
                print("No book found")
            else:
                print("\n---- BOOK LIST ----\n")
                for line in data:
                    print(line.strip())
                print()
    except Exception  as e:
        print("Error:",e)
#update books
def update_book():
    try:
        book_id = input("Enter book ID:")
        books = []
        found = False
        with open(FILE_NAME, 'r') as f:
            for line in f:
                book = line.strip().split(',')
                if book[0] == book_id:
                    new_qty = input("Enter new book quantity:")
                    book[3] = new_qty
                    books.append(",".join(book) + "\n")
                    found = True
                else:
                    books.append(line)
        if found:
            with open(FILE_NAME, 'w') as f:
                f.writelines(books)
            print("Book updated successfully")
        else:
            print("No book found")
    except Exception as e:
        print("Error:",e)
#delete book
def delete_book():
    try:
        search_id = input("Enter id to search:")
        books = []
        found = False
        with open(FILE_NAME, 'r') as f:
            for line in f:
                book = line.strip().split(',')
                if book[0] != search_id:
                    books.append(line)
                else:
                    found = True
        if found:
            with open(FILE_NAME, 'w') as f:
                f.writelines(books)
        else:
            print("No book found")
    except Exception as e:
        print("Error:",e)

# add choice and invoke this function
#then it works
#use while loop for  continues  reputation until it break

