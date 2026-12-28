Menu = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee" : 18,
        },
        "cost": 1.50
    },

    "latte": {
        "ingredients" :{
            "water": 200,
            "milk" : 150,
            "coffee" : 24,
            
        },

        "cost" : 2.50
    },

    "cappuccino" :{
        "ingredients" :{
        "water": 250,
        "milk" : 100,
        "coffee" : 24,
    },
        "cost" : 3.00,
}
}
profit = 0 
resources = {
    "water": 500,
    "milk": 500,
    "coffee" : 500,
}

def is_resources_sufficient(resources_required):
    # Checking if the resources are sufficient or not. 
    for items in resources_required:
        if resources_required[items] > resources[items]:
            print(f"Sorry there is not enough {items}.")
            return False
        else:
            return "sufficient" 

def process_coins():
    print("Please insert coins\n")
    total = int(input("How many quarters: ")) * 0.25
    total += int(input("How many dimes: ")) * 0.1
    total += int(input("How many nickel: ")) * 0.05
    total += int(input("How many pennies: ")) * 0.01
    return total

def is_transaction_successful(money_received, drink_cost):
    if money_received >= drink_cost:
        returned_money = round(money_received - drink_cost , 2)
        print(f"Here is your change: ${returned_money}")
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False


def make_coffee(resource, coffee):
    for item in resource:
        resources[item] -= resource[item]
    print(f"Enjoy your {coffee} drink!!! ")

is_on = True
# Asking the requirements to user:
while is_on:
    coffee = input("What would you like to have? (espresso/latte/cappuccino):").lower()
    if coffee == "off":
        is_on = False
    elif coffee == "report":
        print(f"Water: {resources['water']}") 
        print(f"Milk: {resources['milk']}  ")        
        print(f"Coffee: {resources['coffee']} ")
        print(f"Money: {profit} ")
    elif coffee == "espresso" or coffee == "latte" or coffee == "cappuccino":
        drink = Menu[coffee]
        if is_resources_sufficient(drink["ingredients"]) == "sufficient":
            payment = process_coins()
            if is_transaction_successful(payment, drink["cost"]):
                make_coffee(drink["ingredients"], coffee)
    else:
        print("Enter a correct order!!!")

    

            
