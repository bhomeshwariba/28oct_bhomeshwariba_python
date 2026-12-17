routes = (
    ("Gujarat Express", "Ahmedabad", "Mumbai", "06:00", 490, True),
    ("Saurashtra Express", "Rajkot", "Surat", "07:30", 450, True),
    ("Royal Express", "Junagadh", "Vadodara", "09:15", 350, False),
    ("Desert Express", "Jaipur", "Delhi", "11:00", 280, True),
    ("Coastal Express", "Mumbai", "Goa", "14:30", 590, True),
    ("Mountain Express", "Delhi", "Chandigarh", "18:45", 245, False)
)

print("====== ROUTE CITIES AND LAST TWO FIELDS ======")

for route in routes:

    print("Cities:", route[1:3])

    print("Last two fields:", route[-2:])

print("\n====== FIRST THREE ROUTES ======")

print(routes[:3])

print("\n====== EVERY SECOND ROUTE ======")

print(routes[::2])
