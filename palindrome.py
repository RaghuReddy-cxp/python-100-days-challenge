#palindrome checker (a value that reads same forward and backward)
#palindrome checker for strings
def palindrome_check_string(s):
    try:
        s = s.lower()
        return s == s[::-1]
    except Exception as e:
        print("Error:" , e)
#palindrome checker for numbers
def palindrome_check_number(n):
    try:
        org = n
        reverse = 0
        while n > 0:
            rem = n % 10
            reverse = reverse * 10 + rem
            n = n // 10
        return org == reverse
    except Exception as e:
        print("Error:" , e)
def main():
    try:
        while True:
            print("------Palindrome checker-------")
            print("1.String checker")
            print("2.Number checker")
            print("3.Exit")

            choice = int(input("Enter your choice:"))

            if choice == 1:
                text = input("Enter text to check  wheather it is palindrome or not?:")
                if palindrome_check_string(text):
                    print(f" {text}  is palindrome")
                else:
                    print(f"{text} is not palindrome")
            elif choice == 2:
                num = int(input("Enter number to check if it is palindrome or not?:"))
                if palindrome_check_number(num):
                    print(f" { num} is palindrome")
                else:
                    print(f"{num} is not palindrome")
            elif choice == 3:
                print("Thank you for using palindrome checker")
                exit(0)
            else:
                print("Invalid choice")
    except Exception as e:
        print("Error:" , e)



if __name__ == "__main__":
    main()
