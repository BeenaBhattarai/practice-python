import random

words = ["apple", "banana", "cherry", "date"]
# Choosing a random word
word= random.choice(words)
print(word)

# displaying the blankspace for the word to guess
placeholder= ""
for char in word:
    placeholder += "_ "
print(placeholder)

game_over = False
correct_letters = []

lives = 6 

# Looping through the letters of the word 
while not game_over:
    # Taking input from the user 
    guess = input("Guess a letter: ").lower()
    display = ""
    # Checking if the guess is correct or not:
    for char in word:
        if char == guess:
            display += guess
            correct_letters.append(guess)
        elif char in correct_letters:
            display += char
        else:
            display += "_"

    print(display)

# Maintaining the status of the lives of the players.
    if guess not in word:
        lives -=1
        if lives == 0:
            game_over = True
            print("You loose the game")
            
# Checking if the game is over. 
    if "_" not in display:
        game_over = True
        print("You won")

