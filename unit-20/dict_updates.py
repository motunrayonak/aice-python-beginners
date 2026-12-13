developer={
        "name":"Sarah",
        "age":25,
        "city":"Lagos",
        "skill":"Python"

        }
print(developer)

developer["country"]="Nigeria"
developer["experience"]="Beginner"
print(developer)

developer["age"]=26
print(developer)

removed_skill=developer.pop("skill")
print(removed_skill)

print(developer)
if "name" in developer:
    print(developer["name"])
else:
    print("name key does not exist")

