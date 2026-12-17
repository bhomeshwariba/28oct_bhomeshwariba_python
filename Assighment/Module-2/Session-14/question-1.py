def add_flat(register, wing, flat, owner, due):

    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        'owner': owner,
        'due': due
    }

register = {}

print("===== SOCIETY FLAT REGISTER =====")
print("Enter 'done' in wing to finish.\n")

while True:

    wing = input("Enter Wing (A/B or done): ")

    if wing.lower() == 'done':
        break

    flat = input("Enter Flat Number: ")

    owner = input("Enter Owner Name: ")

    due = float(input("Enter Pending Due Amount: "))

    add_flat(register, wing, flat, owner, due)

    print("Flat added successfully!\n")

print("\n===== SOCIETY REGISTER DETAILS =====")

for wing, flats in register.items():

    print("\nWing:", wing)

    for flat, details in flats.items():

        print("Flat:", flat)
        print("Owner:", details['owner'])
        print("Due Amount: ₹", details['due'])
        print("----------------------")
