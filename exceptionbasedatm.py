#Exception based ATM  using python
class InvalidPINError(Exception):
    pass
class InsufficientPINError(Exception):
    pass
class InvalidAmountError(Exception):
    pass

balance = int(input("Enter balance:"))
correct_Pin = "1234"

try: #withdrawal  form only
    pin = input("Enter PIN:")
    if pin != correct_Pin:
        raise InvalidPINError("Invalid PIN")

    amount = int(input("Enter amount:"))
    if amount <= 0:
        raise InvalidAmountError("Invalid amount")
    if amount > balance:
        raise InsufficientPINError("Insufficient PIN")

    balance -= amount
    print("Withdrawal  successfully ")
except InvalidPINError as e:
    print(e)
except InsufficientPINError as e:
    print(e)
except InvalidAmountError as e:
    print(e)
finally:
    print("thank you for  visiting!")

#deposite form
try:
    pin = input("Enter PIN:")
    amount = int(input("Enter amount:"))
    if pin != correct_Pin:
        raise InvalidPINError("Invalid PIN")
    if amount <= 0:
        raise InvalidAmountError("Invalid amount")
    balance += amount
    print("deposited successfully")
except InvalidPINError as e:
    print(e)
except InsufficientPINError as e:
    print(e)
except InvalidAmountError as e:
    print(e)
finally:
    print("thank you for  visiting!")
    