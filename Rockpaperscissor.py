#rock paper scissors
import random
def rock_paper_scissor():
    while True:
        choice = ['rock', 'paper', 'scissor']
        user = input("Enter rock / paper / scissor:").lower()
        computer = random.choice(choice)

        print("Computer choice:", computer)

        if user == computer:
            print("It's a Tie 🤭 ")

        elif (
                (user == "rock" and computer == "scissor") or
                (user == "scissor" and computer == "paper") or
                (user == "paper" and computer == "rock")
        ):
            print("You Win 😉")

        elif user in choice:
            print("You Lose ")
        else:
            print("Invalid choice")

        print("If you want to play again, press 'y' to play again.")
        s = input("Press 'y' to play again: ").lower()
        if s != 'y':
            print("Thank you for playing")
            break

rock_paper_scissor()
