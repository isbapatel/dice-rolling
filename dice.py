import random
import time

# ask the user if they wanna roll the dice
print("Do you want to roll the dice?(y/n)or(Y/N)or(1/0)")
answer = input()
answer = answer.lower()  # convert to lowercase for easier comparison#
if answer == "1" or answer == "y":
    print("Great! Let's roll the dice.")
    print("How many time you wanna roll a dice?(1-10)")
    times=int(input())
    if times>10:
        print("Please enter a number between 1 and 10")

    else:
        for i in range(times):
            print("Rolling the dice...")
            time.sleep(1)
            # generate a random number between 1 and 6
            dice = random.randint(1, 6)
            print("You rolled a", dice) 

    print("How many dice you wanna roll?(1-10)")
    dice_count=int(input())
    
            

    
else:
    print("Thanks for using the dice roller")