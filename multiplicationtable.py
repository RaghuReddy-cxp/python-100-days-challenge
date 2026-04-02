#multiplication table
from pandas.util import capitalize_first_letter


def  multiplication_table():  #function to produce the multiplication table
    try:
        boolean = True
        while boolean:
            n = int(input("Enter which table you  want to print : "))
            length =int(input("Enter how much lenght you want to print:"))
            print(f"{n} th table is printing now.....")
            for i in range(1 , length + 1):
                print(f"{n} x  {i} = {n * i}") # logic
            print("If you want to print another table? then press 'y/n'")
            s = input().lower()
            if s == 'y':
                boolean = True
            else:
                boolean = False
    except Exception as e:
        print("Error :" ,e)

def main():
    print("*" *10 + capitalize_first_letter("multiplication  table")+"*"*10)
    print(multiplication_table())

if __name__ == "__main__":
    main()

