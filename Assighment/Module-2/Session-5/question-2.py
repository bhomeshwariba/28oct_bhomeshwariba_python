rooms = {
    "R101": {
        "occupant": "Bhumi",
        "rent": 5000,
        "sharing": 2
    },

    "R102": {
        "occupant": None,
        "rent": 4500,
        "sharing": 1
    },

    "R103": {
        "occupant": "Riya",
        "rent": 6000,
        "sharing": 3
    },

    "R104": {
        "occupant": "Krish",
        "rent": 7500,
        "sharing": 2
    },

    "R105": {
        "occupant": None,
        "rent": 8000,
        "sharing": 1
    },

    "R106": {
        "occupant": "Het",
        "rent": 9000,
        "sharing": 3
    }
}

def show_register():

    for room, details in rooms.items():

        occupant = details["occupant"]

        if occupant == None:
            occupant = "Vacant"

        print(f"Room: {room} | Occupant: {occupant} | Rent: ₹{details['rent']} | Sharing: {details['sharing']}")

print("========== BEFORE CHANGES ==========")

show_register()

for room, details in rooms.items():

    if details["sharing"] == 1:

        details["rent"] = round(details["rent"] * 1.10)

rooms["R103"]["occupant"] = "Meera"

rooms["R101"]["occupant"] = None

print("\n========== AFTER CHANGES ==========")

show_register()
