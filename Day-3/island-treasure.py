print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
print("You're at a cross road. Where do you want to go?")
choice = input("     Type 'left' or 'right' \n").lower()
if choice == "left":
    print("You've come to a lake. There is an island in the middle of the lake")
    answer = input("  Type 'wait' to wait for a boat. Type 'swim' to swim across.\n").lower()
    if answer == "wait":
        print("You arrive at the island unharmed. There ia a house with 3 doors.")
        final = input("   One red, one yellow and one blue. Which colour do you choose?\n").lower()
        if final == "yellow":
            print("Congratulations!!! You cracked the island tower.")
        else:
            print("Oh, no!!! There was a snake next to the door that ate you, Game over!!!")
    else:
        print("Oh, no!! The crocodile came chasing you!!! Game over. ")

else:
    print("You fell into a Hole!! Game over.")