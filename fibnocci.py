#fibnocci Generator
def fib(n):
    a , b = 0 , 1
    for _ in range(n):
        yield a
        a , b  = b , a + b
# generate series
def generate_fibonacci():
    n = int(input("Enter number of terms:"))

    if n <= 0:
        print("Please enter a positive number ")
        return
    print(" Fibonacci series: ")
    for num in fib(n):
        print(num , end=" ")
    print()

#main function to program
def main():
    while True:
        print("\n --- Fibonacci series Generator  -----")
        print("1.Generate Fibonacci series")
        print("2.Exit")

        choice = int(input("Enter choice:"))

        if choice == 1:
            generate_fibonacci()
        elif choice == 2:
            print("Thank you!")
            exit(0)
        else:
            print("Invalid choice")

if __name__ == "__main__": #check  wheather  the main  program is in this file or imported
    main()
