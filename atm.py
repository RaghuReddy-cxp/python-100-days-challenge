#Atm  simulation with some basic operations
transactions = [] #list of dictionaries to store the
balance = 0.0
#function to generate  new pin
def generate_pin(old_pin , new_pin , current_pin):
    try:
        if old_pin == current_pin:
            current_pin = new_pin
            print("Pin generated successfully")
        else:
            print("Incorrect old pin")
    except Exception as e:
        print("Error : " ,e)

#function  to deposite amount
def deposite_amount(amount , acc_no):
    try:
        global balance
        pin = int(input("Enter pin :"))
        if pin == acc_pin:
            if amount > 0:
                balance += amount
                transactions.append({
                    "amount": amount,
                    "acc_no" : acc_no,
                    "type" : "deposite"
                })
                print(f"Amount {amount} deposited successfully ")
            else:
                print("Invalid amount")
        else:
            print("Invalid pin")
    except Exception as e:
        print("Error :" , e)

#function to withdraw amount
def withdraw_amount(amount, acc_no):
    try:
        global balance
        global acc_pin
        pin = int(input("Enter pin:"))
        if pin == acc_pin:
            if amount > 0 and amount < balance:
                balance -= amount
                transactions.append({
                    "amount": amount,
                    "acc_no" : acc_no,
                    "type" : "withdraw"
                })
                print(f"Amount {amount} withdraw successfully")
            else:
                print("Insufficient amount")
        else:
            print("Invalid pin")
    except Exception as e:
        print("Error :" , e)
# function  check  balance
def check_balance():
    global balance
    print(f" current balance {balance}")
#transections sections to display all the transactions done by the user
def transection():
    try:
        for transaction in  transactions:
            print(transaction)
    except Exception as e:
        print("Error:" ,e)

def main():
    global balance
    global acc_pin
    while True:
        print("Welcome to ATM")
        print("1.change account pin")
        print("2.deposite amount")
        print("3.withdraw amount")
        print("4.check balance")
        print("5.check transactions")
        print("6.Exit")

        choice = int(input("Enter your choice:"))

        if choice == 1:
            acc_pin = int(input("Enter pin :"))
            old_pin = int(input("Enter old pin :"))
            new_pin = int(input("Enter new pin :"))
            generate_pin(acc_pin, new_pin, old_pin)
        elif choice == 2:
            acc_no = int(input("Enter account no:"))
            amount = int(input("Enter amount:"))
            deposite_amount(amount, acc_no)
        elif choice == 3:
            amount = int(input("Enter amount:"))
            acc_no = int(input("Enter account no:"))
            withdraw_amount(amount, acc_no)
        elif choice == 4:
            check_balance()
        elif choice == 5:
            transection()
        elif choice == 6:
            exit(0)
        else:
            print("Invalid choice")


#check the wheather the main function is imported or actual function
if __name__ == "__main__":
    main()








