def add(n1,n2):
    return n1 + n2

def subtract(n1,n2):
    return n1 - n2

def multiply(n1,n2):
    return n1 * n2

def divide(n1,n2):
    return n1 / n2

operations ={
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    should_continue = True
    num1 = float(input("What's your first number? "))

    while should_continue:
        for symbols in operations:
            print(symbols)
        operator = input("Choose a operator: ")
        num2= float(input("What's your second number? "))
        answer = operations[operator](num1, num2)
        print(f"{num1} {operator} {num2} = {answer}")

        choice = input(f"Type 'y' to continue with {answer} or type 'n' to start a new calculations: ")

        if choice == 'y':
            num1 = answer
        else:
            should_continue = False
            print("\n" * 50)
            calculator()

calculator()