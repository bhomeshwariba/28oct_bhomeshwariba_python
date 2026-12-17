members = [
    ["Rahul", 22, "Ahmedabad", 1500, True],
    ["Priya", 25, "Ahmedabad", 1800, True],
    ["Amit", 28, "Rajkot", 1200, False],
    ["Neha", 23, "Ahmedabad", 2000, True],
    ["Karan", 30, "Surat", 1600, False],
    ["Riya", 21, "Ahmedabad", 1000, True]
]
while True:
    print("===== GYM MEMBERS MENU =====")
    print("1. Show all members")
    print("2. Update fee by name")
    print("3. Remove member by name")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Gym Members:")
        for member in members:
            print(member)

    elif choice == 2:
        name = input("Enter member name: ")
        found = False

        for i in range(len(members)):
            if members[i][0] == name:
                fee = int(input("Enter new monthly fee: "))
                members[i][3] = fee
                print("Fee updated successfully!")
                found = True
                break

        if found == False:
            print("Member not found")

    elif choice == 3:
        name = input("Enter member name: ")
        found = False

        for i in range(len(members)):
            if members[i][0] == name:
                members.pop(i)
                print("Member removed successfully!")
                found = True
                break

        if found == False:
            print("Member not found")

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")



