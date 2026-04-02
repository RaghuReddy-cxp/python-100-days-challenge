#temperature converter
#convert form fahrenheit to celsius
def fahrenheit_to_celsius(f):
    return (f- 32) * 5 / 9
def celsius_to_fahrenheit(c): #convert celsius to fahrenheit
    return (c * 9 / 5) + 32

def celsius_to_kelvin(c):
    return c + 273.15
def kelvin_to_celsius(k):
    return k - 273.15


def main():
    try:
        while True:
            print("------------ Temperature checker --------")
            print("1. Celsius to Fahrenheit")
            print("2. Fahrenheit to Celsius")
            print("3. Celsius to Kelvin")
            print("4. Kelvin to Celsius")

            choice = int(input("Enter your choice:"))

            if choice == 1:
                f = float(input("Enter temperature in Fahrenheit:"))
                print("Temperature in Celsius:", fahrenheit_to_celsius(f))
            elif choice == 2:
                c = float(input("Enter temperature in Celsius:"))
                print("Temperature in Fahrenheit:", celsius_to_fahrenheit(c))
            elif choice == 3:
                c = float(input("Enter temperature in celsius:"))
                print("Temperature in Kelvin:", kelvin_to_celsius(c))
            elif choice == 4:
                k = float(input("Enter temperature in Kelvin:"))
                print("Temperature in Kelvin:", kelvin_to_celsius(k))
            elif choice == 5:
                print("Thank you!")
                exit(0)
            else:
                print("Invalid input")
    except Exception  as e:
        print("Error:" , e)


if __name__ == "__main__":
    main()

