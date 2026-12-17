def add_flat(register, wing, flat, owner, due):
    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        'owner': owner,
        'due': due
    }


def record_payment(register, wing, flat, month, amount):

    if wing in register and flat in register[wing]:

        if 'payments' not in register[wing][flat]:
            register[wing][flat]['payments'] = {}

        register[wing][flat]['payments'][month] = amount

    else:
        print("Flat not found")

register = {}

add_flat(register, 'A', '101', 'Bhumi', 2000)
add_flat(register, 'A', '102', 'Riya', 1500)
add_flat(register, 'B', '201', 'Krish', 3000)

record_payment(register, 'A', '101', 'January', 2000)
record_payment(register, 'A', '101', 'February', 2000)
record_payment(register, 'A', '102', 'January', 1500)
record_payment(register, 'B', '201', 'January', 3000)
record_payment(register, 'C', '301', 'January', 1000)

for wing, flats in register.items():
    print("\nWing:", wing)

    for flat, details in flats.items():
        print("Flat:", flat)
        print("Details:", details)
