students=[
        {"name" : "david", "score": 85},
        {"name":"blessing","score":72},
        {"name":"alice","score":90},
        {"name":"john","score":65},
        {"name":"mary","score":78}
        ]

total=0

for student in students:
    total += student ["score"]
    average= total / len(students)

    sorted_students=sorted(students,key=lambda
                           student:student["name"])

    print("COHORT ANALYSIS")
    print("-----------")
    print(total)
    print(average)
    print("in students sorted by name,")

    for student in sorted_students:
        print(student ["name"])

