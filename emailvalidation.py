# Email  Validation checker
def is_valid_mail(email):
    if " " in  email: #spaces are not allowed
        return False
    # '@' symbol is not more than one
    if email.count("@") != 1:
        return False
    # split the mail into two parts
    username , domain = email.split("@")
    # check username and domain individually
    if username == "" or domain == "":
        return False
    # '.' is major thing in domain
    if "." not in domain:
        return False
    # didn't start with '.'
    if domain.startswith(".") or domain.endswith('.'):
        return False

    return True

email = input("Enter your email:").lower()

if is_valid_mail(email):
    print("✅ Valid Email Address")
else:
    print("❌ Invalid Email Address")


