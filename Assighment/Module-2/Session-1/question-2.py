members = [
    ["Rahul", 22, "Ahmedabad", 1500, True],
    ["Priya", 25, "Ahmedabad", 1800, True],
    ["Amit", 28, "Rajkot", 1200, False],
    ["Neha", 23, "Ahmedabad", 2000, True],
    ["Karan", 30, "Surat", 1600, False],
    ["Riya", 21, "Ahmedabad", 1000, True]
]

for i in range(len(members)):
    if members[i][2] == "Ahmedabad":
        members[i][3] = members[i][3] + 200

members[0][4] = False

members[1][2] = "Rajkot"

print("Updated Gym Members Information")
print("--------------------------------")

for i in range(len(members)):
    print(members[i])
