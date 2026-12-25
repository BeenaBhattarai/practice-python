import random


number= random.randint(1,101)
print(number)


def game(attempts):
    game_over = True
    while game_over:
        if attempts == 0:
            print("You are out of attempts!! ")
            game_over = False
        else:
            print(f"You have {attempts} attempts remaining to guess the number.")
            guess_number = int(input("Make a guess:"))
            if guess_number == number :
                print("Congratulations!!!, You won the game")
                game_over = False
            elif guess_number > number :
                attempts -= 1
                print("Too High")
            elif guess_number < number :
                attempts -= 1
                print("Too Low")
            if guess_number != number and attempts!=0 :
                print("Guess again!!")
            
def game_continue():               
    print("Welcome to the Number Guessing Game!! ")
    print("I'm thinking of a number between 1 and 100.")
    game_level = input("Choose a difficulty. Type 'easy' or 'hard: ")
    if game_level == 'easy':
        game(attempts=10)
    elif game_level == 'hard':
        game(attempts=5)

game_continue()
