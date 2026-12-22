person = {
    "name": "Beena",
    "age": 25,
}

# Accessing the value using key in dictionary
print(f"The value of the key 'name' is {person["name"]}")

# Changing the value through the key
person["age"] = 24
print(f"The changed value of the key 'age' is {person["age"]}")


# Accessing the keys and values using loop.
print("All the Keys and values present in the dictionary:")
for key in person:
    print(f"{key}:")
    print(person[key])

