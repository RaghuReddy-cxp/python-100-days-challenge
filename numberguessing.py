#Numerber guessing game
import random  # importing random module

try:
    print("="* 10 + "" +"Wellcome To NUmber Guessing Game"  + ""  + "=" *10)
    boolean = True
    while boolean:
        num = int(input("what is the highest number you  want  to give ? : "))
        guess = random.randint(1,num)
        fault = True
        while fault:
            n = int(input(f"Enter the number you guessed between 1 and {num} :"))
            if n > guess:
                print("you guessed Too high")
            elif n < guess:
                print("you guessed too low")
            else:
                print(f"congratulations! you got the number {guess}")
                fault = False
        print("can you guess again?")
        s =input("press 'yes' or for quite the game press 'no'").lower()
        if s == 'yes':
            boolean = True
        else:
            boolean = False
except Exception as e:
    print("Error :" ,e)
