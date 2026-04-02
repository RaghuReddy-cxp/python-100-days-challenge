#log analyzer implemented by using python
#used for storing  the logs of servers and web  applications and apps
import re
def count_log_levels(filename):# it will a file as its input and analyze it
    try:
        info = warning = error  = 0
        with open(filename,'r') as f:
            for line in  f:
                if "INFO" in f:
                    info += 1
                elif "WARNING" in f:
                    warning += 1
                elif "ERROR" in f:
                    error += 1
        print("INFO:",info)
        print("WARNING:",warning)
        print("ERROR:",error)
    except FileNotFoundError:
        print("File not found")
def  search_log_by_keyword(filename, keyword): #search by keyword
    try:
        with open(filename, 'r') as f:
            for line in f:
                if keyword.lower() in line.lower():
                    print(line.strip())
    except FileNotFoundError:
        print("File not found")

#extract ip address of server
def extract_ips(filename):
    try:
        ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        ips = []
        with open(filename, 'r') as f:
            for line in f:
                found = re.findall(ip_pattern, line)
                ips.extend(found)
        print("IP Addresses found:")
        for i in ips:
            print(i)
    except FileNotFoundError:
        print("File not found")

#error frequency report
def error_report(filename):
    try:
        errors = {}
        with open(filename, 'r') as f:
            for line in f:
                if "ERROR" in line:
                    msg = line.strip()
                    errors[msg] = errors.get(msg , 0) + 1
        print("error  frequency:")
        for k ,  v in errors.items():
            print(v , "->" , k)
    except FileNotFoundError:
        print("File not found")

while True:
    print("\n1.Count Log Levels")
    print("2.Search Logs")
    print("3.Extract IPs")
    print("4.Error Report")
    print("5.Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        count_log_levels("app.log")# remove the default file and pass the actual file
    elif choice == "2":
        search_log_by_keyword("app.log", input("Enter keyword: "))
    elif choice == "3":
        extract_ips("app.log") # pass actual file
    elif choice == "4":
        error_report("app.log")#pass actual file
    elif choice == "5":
        break
    else:
        print("Invalid choice")



