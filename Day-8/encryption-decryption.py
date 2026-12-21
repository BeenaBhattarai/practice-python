alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def ceaser(shifted_amount, original_text, encode_decode):
    cipher = ""

    if encode_decode == "decode":
        shifted_amount *= -1

        for letters in original_text:
            if letters not in alphabets:
                    cipher += letters
            else:
                shifted_position = alphabets.index(letters) + shifted_amount
                shifted_position %= len(alphabets)
                cipher += alphabets[shifted_position]

        print(f"here is the {encode_decode} result: {cipher}")



should_continue = True

while should_continue:
    direction = input( "Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift amount:\n").lower())

    ceaser(shifted_amount=shift, original_text= text, encode_decode= direction)

    con = input("Would you like to continue?[Y/N]\n ").lower()

    if con == "n":
            should_continue = False
            print("GoodBye!!!")
























































