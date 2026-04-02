#recursive tools project
#1.recursive factorial tool
import os
def  fact(n):
    if n == 1:
        return 1
    else:
        return n * fact(n -1)

#2.fibnocci series using recursion
def fib(n):
    if n == 0 or n == 1:
        return n
    else:
        return fib(n-1) + fib(n-2)

#using generators
def fibn(n):
    a,b = 0,1
    for _ in range(n):
        yield a
        a, b = b , a + b

def fibm():
    n =int(input("Enter number of series:"))
    if n <= 0:
        print("value must be greater than 0")

    for num in fib(n):
        fibn(num)

#recursivly checking files in the directory

def file_checking(path):
    try:
        if  not os.path.exists(path):
            print("not a valid path")
        for file in os.listdir(path):
            file_path = os.path.join(path, file)
            if os.path.isfile(file_path):
                file_checking(file_path)
            else:
                print(file_path)
    except Exception as e:
        print("Error:",e)

#palindrome checker
def palindrome(text):
    if len(text) <= 1:
        return True
    if  text[0] != text[-1]:
        return False
    else:
        return palindrome(text[1:-1])
    
palindrome("hello world")
#invoke all the function definitions here
n = int(input("Enter number of series:"))
fact(n)
fib(n)