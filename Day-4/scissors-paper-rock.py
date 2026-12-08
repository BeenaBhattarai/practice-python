import random

player_choice= int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors."))
computer_choice = random.randint(0,2)

print(f"Computer choiced={computer_choice}")

if computer_choice == 0 and player_choice == 2:
    print("Sorry, You loosed the game!!!")
elif player_choice == 0 and computer_choice == 2:
    print("Congratulations!!! You won the game!!!")
elif player_choice == computer_choice :
    print("It's a draw!!!")
elif computer_choice > player_choice :
    print("Sorry, You loose the game!!!")
else:
    print("Sorry, You've entered the invalid number, You loose!!!!")