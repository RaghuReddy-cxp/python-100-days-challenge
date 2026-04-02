# Simple calculator using functions and return  statement
def add(x,y):
    return x + y
def mul(x , y):
    return x * y
def sub(x ,y):
    return x - y
def div(x ,y): # floor division  which  always give integer as result
    try:
        if y == 0:
            raise ZeroDivisionError
        return x // y
    except ZeroDivisionError as e:
        print("error :" ,e)

def  normaldiv(x , y): # normal division either integer or floating point as result
    try:
        if  y == 0:
            raise ZeroDivisionError
        return x / y
    except ZeroDivisionError as e:
        print("Error :" , e)

def pow(x , y):
    return x ** y

def mod(x , y):
    return x % y

def main():
        print("1.Add")
        print("2.subtract")
        print("3.multiply")
        print("4.divide")
        print("5.normal div")
        print("6.modulas division")
        print("7.power")
        print("8.exit")
        choice = int(input("Enter your choice to process....:"))
        while True:
            try:
                a = int(input("Enter a value :"))
                b = int(input("Enter b value :"))
                while True:
                    choice = int(input("Enter  your choice :"))
                    if choice == 1:
                        print(add(a,b))
                    elif choice == 2:
                        print(sub(a ,b))
                    elif choice == 3:
                        print(mul(a,b))
                    elif choice == 4:
                        print(div(a ,b))
                    elif choice == 5:
                        print(normaldiv(a,b))
                    elif choice == 6:
                        print(pow(a,b))
                    elif choice == 7:
                        print(mod(a,b))
                    elif choice == 8:
                        break
                    else:
                        print("Invalid operation! please try again")
            except Exception as e:
                print("Error:", e)
if __name__ == "__main__":
    main()



