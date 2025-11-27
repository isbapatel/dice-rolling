import random
import time

answer = int(input("Do you wanna roll the dice? (1 for yes, 0 for no) "))
if answer == 1:
    print("Let's play the game!!!")
    time.sleep(1)

    # Get number of dice
    while True:
        try:
            dice_count = int(input("How many dice do you want to roll? (1-10) "))
            if 1 <= dice_count <= 10:
                break
            print("Invalid input, please enter a number between 1 and 10.")
        except ValueError:
            print("Invalid input, please enter a valid number.")

    # Get number of sides per dice
    while True:
        try:
            dice_sides = int(input("How many sides does the dice have? (4,6,8,10,12,20) "))
            if dice_sides in [4, 6, 8, 10, 12, 20]:
                break
            print("Invalid input, please enter one of 4, 6, 8, 10, 12, or 20.")
        except ValueError:
            print("Invalid input, please enter a valid number.")

    # Get number of times to roll
    while True:
        try:
            roll_times = int(input("How many times do you want to roll the dice? (1-100) "))
            if 1 <= roll_times <= 100:
                break
            print("Invalid input, please enter a number between 1 and 100.")
        except ValueError:
            print("Invalid number, please enter a valid number.")

    # Rolling the dice
    for i in range(roll_times):
        print("\nRolling the dice...")
        time.sleep(1)
        rolls = [random.randint(1, dice_sides) for _ in range(dice_count)]
        print(f"Roll {i+1}: {rolls}")

    print("\nThanks for playing!")
    time.sleep(1)
    print("Goodbye!")

else:
    print("Thanks for playing! Goodbye!")
