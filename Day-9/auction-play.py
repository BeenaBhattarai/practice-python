# Calculating the highest bidders and bidding amount
def bidding_dictionary(bidding):
    highest = 0
    for bidders in bidding:
        bidding_amount = bidding[bidders]
        if bidding_amount > highest:
            highest = bidding_amount
            winner = bidders
    print(f"The winner is {winner} with bidding amounts to ${bidding_amount}")


bid = {}
should_continue = True
while should_continue:
    # Asking the name and price to the bidders
    name = input("what's your name: ")
    price = int(input("What's your bid price? $"))
    bid[name] = price
    # Asking if there are any other bidders available in the auction. 
    con = input("Are there any other bidders?Enter Yes/No ").lower()
    if con == "no":
        should_continue = False
        bidding_dictionary(bidding=bid)
    elif con == "yes":
        print("\n" *100)






