def calculate_love_score(name1, name2):
    # Combining and keeping it in lowercase. 
    combine_name = name1 + name2
    combine_name = combine_name.lower()


# Counting the letters in the name
    t = combine_name.count("t")
    r = combine_name.count("r")
    u = combine_name.count("u")
    e = combine_name.count("e")
    true = t + r + u + e

    l = combine_name.count("l")
    o = combine_name.count("o")
    v = combine_name.count("v")
    e = combine_name.count("e")
    love = l + o + v + e

# Calculating the love score.
    love_score = int(str(true) + str(love))
    print(f"The input name's love score is {love_score}")

name1 = input("Enter a name: ")
name2 = input("Enter another name: ")
calculate_love_score(name1, name2)