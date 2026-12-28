from menu import Menu
from menu import MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()
menu = Menu()

is_on = True

while is_on:
    options = menu.get_items()
    coffee = input(f"What would you like? {options}:").lower()
    if coffee == "off":
        is_on = False
    elif coffee == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(coffee)
        if coffee_maker.is_resource_sufficient(drink):
            if money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)
            


    
    
    