members = [
    ["Rahul", 22, "Ahmedabad", 1500, True],
    ["Priya", 25, "Ahmedabad", 1800, True],
    ["Amit", 28, "Rajkot", 1200, False],
    ["Neha", 23, "Ahmedabad", 2000, True],
    ["Karan", 30, "Surat", 1600, False],
    ["Riya", 21, "Ahmedabad", 1000, True]
]

print("Gym Members Information")
print("-----------------------")

for i in range(len(members)):
    print("Name:", members[i][0],)
    print( "Age:", members[i][1],)
    print("City:", members[i][2],)
    print("Monthly Fee: ₹", members[i][3],)
    print("Active Status:", members[i][4])
