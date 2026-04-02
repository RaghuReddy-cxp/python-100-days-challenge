#basic level  password strength checking
def basic_password():
    password = input("Enter password:")

    if len(password) > 6:
        print("weak  password")
    elif len(password) < 10:
        print("medium password")
    else:
        print("Strong password")


#intermediate password strength checking
def intermediate():
    password =  input("Enter password:")

    has_upper= False
    has_lower = False
    has_digit = False

    for ch in password:
        if ch.isupper():
            has_upper= True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit= True

    if len(password) < 6:
        print("weak password")
    elif has_upper  and has_lower and has_digit:
        print("Strong password")
    else:
        print("medium password")


#password Strength score concepts we are using(lists , scoring logic)

def password_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if any(ch.upper() for ch in password):
        score +=1
    if any(ch.islower() for ch in password):
        score += 1
    if any(ch.isdigit() for ch in password):
        score += 1
    if any(ch in "!@#$%^&*" for ch in password):
        score += 1
    return score
pwd = input("Enter password :")
strength =password_strength(pwd)
if strength <=2:
    print("weak  password")
elif strength == 3:
    print("medium password")
else:
    print("strong password")


#at last type of password strength checking

def check_password(password):
    rules = {
        "minimum 8 characters" : len(password) >=8,
        "uppercase letter":any(c.isupper() for c in password),
        "lowercase letter": any(c.islower()  for c in password),
        "digit": any(c.isdigit() for c in password),
        "special characters": any(c in "!@#$%^&*" for c in password)
    }

    for rule , status in rules.items():
        print(f"{rule}: {'✔' if status else '✘'} ")
check_password(input("enter password:"))

