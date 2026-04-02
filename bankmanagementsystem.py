#Bank Management system using files
ACCOUNTS = "accounts.txt"
TRANSACTIONS ="transactions.txt"
#create  account for  new users
def create_account():
    try:
        acc_no = input("Enter account number:")
        name = input("Enter Holder name:")
        pin = input("Enter PIN:")
        balance = input("Enter initial balance:")
        with open(ACCOUNTS, "a") as f:
            f.write(f"{acc_no},{name},{pin},{balance}\n")
        with open(TRANSACTIONS, "a") as f:
            print(f"{acc_no},{name},{pin},{balance}\n")
        print("Account created successfully")
    except Exception as e:
        print("Error:", e)

#view accounts details
def view_account(acc_no):
    try:
        with open(ACCOUNTS,"r") as f:
            for line in f:
                a , name , pin , bal = line.strip().split(',')
                if a == acc_no:
                    print("Account No:", a)
                    print("Holder Name :", name)
                    print("Balance :", bal)
                    return
        print("Account not found")
    except FileNotFoundError:
        print("Account not found")

#deposite money
def deposite(acc_no, amount):
    try:
        accounts = []
        with open(ACCOUNTS, "r") as f:
            accounts = f.readlines()
        with open(ACCOUNTS, "w") as f:
            for line in accounts:
                a, name, pin, bal = line.strip().split(',')
                if a == acc_no:
                    bal = str(int(bal) + int(amount))
                    print("Deposited successfully")
                f.write(f"{a},{name},{pin},{bal}\n")
        with open(TRANSACTIONS, "a") as f:
            print("deposite Transactions\n")
            print(f"{acc_no},{name},{pin},{amount}\n")
    except FileNotFoundError:
        print("Account not found")
#withdraw amount
def withdraw(acc_no, amount):
    try:
        accounts = []
        found = False

        with open(ACCOUNTS, "r") as f:
            accounts = f.readlines()

        with open(ACCOUNTS, "w") as f:
            for line in accounts:
                a, name, pin, bal = line.strip().split(',')
                bal = int(bal)
                if a == acc_no:
                    found = True
                    if bal >= amount:
                        bal -= amount
                        print(f"Withdrawal successfully of amount {amount}")
                    else:
                        print(f"Insufficient amount: {bal}")
                f.write(f"{a},{name},{pin},{bal}\n")
        with open(TRANSACTIONS, "a") as f:
            print("Transaction Withdrawal\n")
            print(f"{acc_no},{name},{pin},{amount}\n")
        if not found:
            print("Account not found")
    except FileNotFoundError:
        print("Account not found")

#delete account
def delete_account(acc_no):
    try:
        with open(ACCOUNTS, "r") as f:
            lines = f.readlines()
        with open(ACCOUNTS, "w") as f:
            for line in lines:
                if not line.startswith(acc_no + ","):
                    f.write(line)
        print("Account deleted successfully")
    except FileNotFoundError:
        print("Account not found")

def main():
    while True:
        print("Welcome to Bank Management System")
        print("*" * 10 + "*" * 10)
        print("\n 1.create account \n 2.view account \n 3.deposite account \n 4.withdraw account \n 5.delete account \n 6.exit \n")
        choice = input("Enter your choice:")

        if choice == "1":
            create_account()
        elif choice == "2":
            view_account(input("Enter account number:"))
        elif choice == "3":
            deposite(input("Enter account number:") , input("Enter amount:"))
        elif choice == "4":
            withdraw(input("Enter account number:") , int(input("Enter amount:")))
        elif choice == "5":
            delete_account(input("Enter account number:"))
        elif choice == "6":
            print("Thank you for using Bank Management System. Have a nice day!")
            exit(0)
        else:
            print("Invalid choice")
#check the main function position
if __name__== "__main__":
    main()