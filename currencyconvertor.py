#currency convertor using dictionary
rates = {
    "USD" : 1.0,
    "INR" : 83.0,
    "EUR" : 0.92,
    "GBP" : 0.78
}

print("currency checker")
print("Available currencies : USD , INR , EUR , GBP")
#we want  to change our actual currency
form_currency = input("Enter from currency :").upper()
#to this currency
to_currency = input("Enter to currency:").upper()
amount = float(input("Enter amount:"))

try:
    if form_currency in rates and to_currency in rates:
        converted_amount = (amount / rates[form_currency]) * rates[to_currency]
        print(f"{amount} {form_currency} = {converted_amount:.2f} {to_currency}")
    else:
        print("Invalid input")
except ValueError as e:
    print("Error:invalid input" , e)

