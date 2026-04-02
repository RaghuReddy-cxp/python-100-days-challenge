#pattern printing
def pattern(n):
    #right angle triangle
    print("Right angle triangle")
    for i in range(1 , n + 1):
        print("*" * i)
    print('\n')

    #inverted right triangle
    print("Inverted Right angle tringle")
    for i in range(n, 0 , -1):
        print("*" * i)
    print('\n')

    #pyramid pattern
    print("Pyramid pattern")
    for i in range(n):
        print(" " *(n-i-1) + "*" *(2 * i + 1))
    print('\n')

    #inverted pyramid
    print("Inverted pyramid pattern")
    for i in range(n , 0 , -1):
        print(" " *(n-i) + "*" * (2 * i + 1))
    print('\n')

    #square pattern
    print("Square pattern")
    for i in range(n):
        print("*" * n)
    print('\n')

    #number triangle
    print("Number triangle")
    for i in range(1 , n + 1):
        for j in range(1 , i + 1):
            print(j , end = "")
    print('\n')

    #repeating number triangle
    print("Repeated numbers")
    for  i in  range(1 , n + 1):
        print(str(i) * i)
    print("\n")

    #floyd's triangle
    print("Floyd's triangle")
    num = 1
    for i in range(1 , n + 1):
        for j in range(i):
            print(num , end = " ")
            num += 1
    print('\n')

    #dimond pattern
    print("Dimond pattern")
    for i in range(1 , n + 1):
        print(" " * (n - i) + "*" * (2 * i + 1) )
    for i in range(n-1 , 0 , -1):
        print(" " * (n - i) + "*" *(2 * i + 1))
    print('\n')

    # hollow square
    print("Hollow square pattern")
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n-1 or j == 0 or j == n-1:
                print("*" , end = "")
            else:
                print(" " , end = "")
        print()
pattern(5)