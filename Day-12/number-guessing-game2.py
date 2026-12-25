# Choosing a random number between 1 and 100.
import random 

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5


# Function to check user's guess against actual answer.
def check_answer(user_guess, actual_answer, turns):
    if user_guess < actual_answer:
        print("Too Low!")
        return turns - 1
    elif user_guess > actual_answer:
        print("Too High!!")
        return turns - 1
    else:
        print(f"You got it !! The answer was {actual_answer}")
    
# Function to set difficulty
def set_difficulty():
    level = input("Choose a difficulty. Type 'easy' or 'hard: ")
    if level == "easy":
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS


def game():
    print("Welcome to the Number Guessing Game!! ")
    print("I'm thinking of a number between 1 and 100.")
    answer= random.randint(1,100)
    print(answer)
    guess = 0

    # Let the user guess a number
    turns = set_difficulty()
    while guess != answer:
        print(f"You have {turns} attempts remaining to guess the number.")
        guess = int(input("Make a guess:"))
        turns = check_answer(guess, answer, turns)
        if turns == 0 :
            print("You loose")
            return 
        else:
            print("Guess again!!!")
    

game()



