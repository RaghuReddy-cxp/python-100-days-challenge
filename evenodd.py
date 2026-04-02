def Even(n):   #even odd checking
    try:  # error handling
        if n % 2 == 0:
            print(f" given number  {n} is even")
        else:
            print(f"{n} is a odd number")

        print("If you  want to check  prime number ?")
        string = input("than press 'yes' if not press 'no'").lower()
        if string == 'yes':
            prime(n)
        else:
            print("Exiting....")
            return
    except Exception as e:
        print("Error:" , e)

def prime(n):
    try:
        if n <= 1:
            return False
        if n <= 3:
            return True
        if  n % 2 == 0 or n % 3 == 0:
            return False

        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True
    except Exception as e:
        print("Error:" , e)


while True:
    try:
        print("To check  the Given number is Even or Odd")
        n = int(input("Enter a  number :"))
        print(Even(n))
        print("if you want to pass another number press 'yes' or press 'no ?")
        s = input().lower()
        if s == 'yes':
            print(Even(n))
        else:
            print("Exit..")
            break
    except Exception as e:
        print("Error:" , e)





