nested_list = ["A", "B", ["C", "D"]]
print(nested_list[2][1])

travel_log = {
    "Nepal":{
        "cities_visited" : ["Btm", "Ktm", "Brt"],
        "total_visits" : 13,
    },
    "India":{
        "cities_visited" : ["Delhi", "Siliguri"],
        "total_visits" : 13,
    },
}

print(travel_log["India"]["cities_visited"][0])