from gamedata import data
import random

def format_data(accounts):
    account_name = accounts["name"]
    account_desc = accounts["description"]
    account_country = accounts["country"]
    return (f"{account_name}, a {account_desc}, from {account_country}")


def check_answer(user_choice, a_followers, b_followers):
    if a_followers > b_followers:
        return user_choice == "a"
    else:
        return user_choice == "b"



score = 0 
account_a = random.choice(data)

game_continue= True
while game_continue:
    # Generating a random account from the game data.
    account_b = random.choice(data)
    if account_a == account_b:
        account_b = random.choice(data)


    # Printing the data in a format: 
    print(f"Compare A: {format_data(account_a)}")
    print("VS")
    print(f"Against B: {format_data(account_b)}")

    # Asking the user to choose between the two.
    choice = input("Who has more followers? Type 'A' or 'B': ").lower()

    account_a_followers = account_a["follower_count"]
    account_b_followers = account_b["follower_count"]


    is_correct = check_answer(choice, account_a_followers, account_b_followers)
    if is_correct:
        score += 1  
        print(f"You're right. Your current score is {score}")
        account_a = account_b
    else:
        print(f"Sorry!! That's wrong. Your final score is {score}")
        game_continue = False

