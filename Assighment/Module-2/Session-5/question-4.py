rooms = {
    "R101": {
        "occupant": "Bhumi",
        "rent": 5000,
        "sharing": 2,
        "meals": {
            "breakfast": True,
            "lunch": True,
            "dinner": False
        }
    },

    "R102": {
        "occupant": None,
        "rent": 4500,
        "sharing": 1,
        "meals": {
            "breakfast": True,
            "lunch": False,
            "dinner": True
        }
    },

    "R103": {
        "occupant": "Meera",
        "rent": 6000,
        "sharing": 3,
        "meals": {
            "breakfast": True,
            "lunch": True,
            "dinner": True
        }
    },

    "R104": {
        "occupant": "Krish",
        "rent": 7500,
        "sharing": 2,
        "meals": {
            "breakfast": False,
            "lunch": True,
            "dinner": True
        }
    },

    "R105": {
        "occupant": None,
        "rent": 8800,
        "sharing": 1,
        "meals": {
            "breakfast": True,
            "lunch": True,
            "dinner": True
        }
    },

    "R106": {
        "occupant": "Het",
        "rent": 9000,
        "sharing": 3,
        "meals": {
            "breakfast": False,
            "lunch": False,
            "dinner": True
        }
    }
}

room = input("Enter Room Number: ")


if room in rooms:

    details = rooms[room]

    occupant = details["occupant"]

    if occupant == None:

        print("Occupant: Vacant")

    else:

        print("Occupant:", occupant)

        meals = details["meals"]

        meal_charge = 0

        if meals["breakfast"] == True:
            meal_charge += 30

        if meals["lunch"] == True:
            meal_charge += 60

        if meals["dinner"] == True:
            meal_charge += 60

        monthly_meal_charge = meal_charge * 30

        total_bill = details["rent"] + monthly_meal_charge

        print("Rent: ₹", details["rent"])

        print("Monthly Meal Charges: ₹", monthly_meal_charge)

        print("Monthly Bill: ₹", total_bill)

else:

    print("Room not found")


