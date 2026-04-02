#Email slicer
email = input("Enter your mail:").lower()
#checking for any gap in between the mails
if " " in email:
    print("Invalid email")
    exit(0)
#split the mail into two parts for the given condition
username , domain = email.strip().split("@")
if domain.count("@") > 1:
    print("Invalid domain")
    exit(0)
#divide the domain name and extension
domain_name , extension = domain.split(".")
print("Username:" , username)
print("Domain:", domain_name)
print("Extension:", extension)