print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? "))
people = int(input("How many people to split the bill? "))
total_bill = bill + tip
total_bill /= people
round(total_bill,2)
print(f"Each person should pay: ${total_bill}")
