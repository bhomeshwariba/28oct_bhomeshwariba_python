members = [
    ["Rahul", 22, "Ahmedabad", 1500, True],
    ["Priya", 25, "Ahmedabad", 1800, True],
    ["Amit", 28, "Rajkot", 1200, False],
    ["Neha", 23, "Ahmedabad", 2000, True],
    ["Karan", 30, "Surat", 1600, False],
    ["Riya", 21, "Ahmedabad", 1000, True]
]

members[0][4] = False
members[1][4] = False

for member in members[:]:
    if member[4] == False:
        members.remove(member)

removed = members.pop(0)

print("Removed:", removed)

print("Remaining Gym Members:")
for member in members:
    print(member)
