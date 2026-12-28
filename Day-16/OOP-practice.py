from prettytable import PrettyTable

table = PrettyTable()
table.add_column("City Name", ["Birtamode", "Gauradha", "Shanischare", "Chandragadi"])
table.add_column("Municipality", ["Birtamode" , "Damak", "Arjundhara","Bhadrapur"])
table.align ="l"
print(table)
