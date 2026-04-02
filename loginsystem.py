#login  system using python
# check checking credentials for a specific user
users = {}
while True:
    username = input("Enter username:")
    password = input("Enter password:")
    if username in users:
        if users[username] == password:
            print("Login successful")
            break
        else:
            print("Login failed")
            break
    else:
        users[username] = password
        print(f"{username} Register successful")






