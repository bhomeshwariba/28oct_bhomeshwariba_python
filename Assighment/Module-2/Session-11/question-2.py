import math

x1 = 0
y1 = 0

x = int(input("Enter customer x coordinate (0-20): "))
y = int(input("Enter customer y coordinate (0-20): "))

if 0 <= x <= 20 and 0 <= y <= 20:

    distance = math.sqrt((x - x1)**2 + (y - y1)**2)

    print("Distance:", round(distance, 1), "km")

    if distance <= 5:
        print("Free delivery")
        delivery_charge = 0
    else:
        print("Paid delivery")
        delivery_charge = math.ceil(distance) * 10

    tiffins = int(input("Enter number of tiffins (1-40): "))

    if 1 <= tiffins <= 40:

        bags = math.ceil(tiffins / 4)

        free_tiffins = math.floor(tiffins / 5)

        print("\n----- Tiffin Order Details -----")
        print("Total tiffins:", tiffins)
        print("Bags needed:", bags)
        print("Free tiffins earned:", free_tiffins)
        print("Delivery charge: Rs.", delivery_charge)

    else:
        print("Please enter tiffins between 1 and 40.")

else:
    print("Please enter coordinates between 0 and 20.")
