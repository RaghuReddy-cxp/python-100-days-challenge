#dice rolling simulation
import random

while True:
    input("Press Enter to roll the dice....")
    dice = random.randint(1,6)
    print("🎲  you  rolled :" , dice)

    choice = input("Roll again ? (y/n):").lower()
    if choice != 'y':
        print("thank for playing")
        break
