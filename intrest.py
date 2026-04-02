#simple intrest and compound intrest calculator
def simple_intrest(p , r , t): #simple intrest
    return (p * r * t) / 100

def compound_intrest(p , r , t): #compound intrest
    return p *( 1 + r / 100) ** t - p

def main():
    try:
        print("\n.-------Intrest calculator ------")
        print("1.simple intrest")
        print("2.compound intrest")
        print("3.exit")

        choice = int((input("Enter your choice :")))
        p = float(input("Enter principal:"))
        r = float(input("Enter rate of intrest:"))
        t = float(input("Enter time (years) :"))

        if choice == 1:
            print("simple intrest " ,simple_intrest(p , r , t))
        elif choice == 2:
            print("compound intrest " ,compound_intrest(p , r , t))
        elif choice == 3:
            print("Exiting......")
            exit(0)
        else:
            print("Invalid choice")
    except Exception as e:
        print("Error :" ,e)


if __name__ == "__main__":
    main()

