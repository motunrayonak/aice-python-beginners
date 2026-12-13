cities={
        "lagos":{
            "country":"Nigeria",
            "population":150000000,
            "area":1171
            },

            "nairobi":{
            "country":"kenya",
            "population":5000000,
            "area":696
            },

            "accra":{
            "country":"ghana",
            "population":2500000,
            "area":225
            }
            }
total_population=0
for city, details in cities.items():
    print(
        f"city:{city}/"
        f"country:{details['country']}|"
        f"population:{details['population']:,}|"
        f"area:{details['population']:,}|"
        f"area:{details['area']}km²")
    total_population += details ["population"]
    print("\n total population:", f"{total_population:,}")

        





        

