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
add_flat(register, 'A', '103', 'Het', 0)

add_flat(register, 'B', '201', 'Krish', 3000)
add_flat(register, 'B', '202', 'Veer', 1000)
add_flat(register, 'B', '203', 'Priya', 500)

record_payment(register, 'A', '101', 'January', 1000)
record_payment(register, 'A', '101', 'February', 1000)
record_payment(register, 'A', '102', 'January', 1500)
record_payment(register, 'B', '201', 'January', 2000)
record_payment(register, 'C', '301', 'January', 1000)

society_outstanding = 0

print("\n========== SOCIETY PAYMENT REPORT ==========")

for wing, flats in register.items():

    total_dues = 0
    total_paid = 0

    print("\nWing:", wing)

    for flat, details in flats.items():

        dues = details['due']
        paid = 0

        if 'payments' in details:
            paid = sum(details['payments'].values())

        outstanding = dues - paid

        total_dues += dues
        total_paid += paid

        print("Flat:", flat)
        print("Owner:", details['owner'])
        print("Dues:", dues)
        print("Paid:", paid)
        print("Outstanding:", outstanding)

    wing_outstanding = total_dues - total_paid
    society_outstanding += wing_outstanding

    print("\nTotal Dues:", total_dues)
    print("Total Paid:", total_paid)
    print("Wing Outstanding:", wing_outstanding)

print("\n========== WHOLE SOCIETY ==========")
print("Society Outstanding:", society_outstanding)


