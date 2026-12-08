import random 

alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
special_symbols = ['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~']
num = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

print("Welcome to the Password Generator!")
letters =int(input("How many letters would you like in your password?\n"))
symbol= int(input("How many symbols would you like?\n"))
numbers = int(input("How many numbers would you like?\n"))

password = []
for char in range(0, letters +1):
    password.append(random.choice(alphabets))

for char in range(0, symbol +1):    
    password.append(random.choice(special_symbols))

for char in range(0, numbers +1):
    password.append(random.choice(num))

random.shuffle(password)

final_password = ""

for x in password:
    final_password += x

print(f"Your password is : {final_password}")
