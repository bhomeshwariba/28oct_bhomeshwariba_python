import math
import random

print("===== TIFFIN DELIVERY DESK =====")

for i in range(1, 4):

    print(f"\n----- Order {i} -----")

    x = int(input("Enter X coordinate: "))
    y = int(input("Enter Y coordinate: "))

    distance = math.sqrt(x**2 + y**2)
    print("Distance:", round(distance, 1), "km")

    tiffins = int(input("Enter number of tiffins (1-40): "))

    bags = math.ceil(tiffins / 4)

    free_tiffins = math.floor(tiffins / 5)

    paid_tiffins = tiffins - free_tiffins

    if distance <= 5:
        delivery_charge = 0
    else:
        delivery_charge = math.ceil(distance) * 10

    order_id = random.randint(1000, 9999)
    lucky_value = random.random()

    if lucky_value < 0.2:
        discount = 50
        discount_status = "Yes"
    else:
        discount = 0
        discount_status = "No"

    food_total = paid_tiffins * 70
    total = food_total + delivery_charge - discount

    print("\n========== ORDER BILL ==========")
    print("Order ID:", f"TF-{order_id}")
    print("Distance:", round(distance, 1), "km")
    print("Total Tiffins:", tiffins)
    print("Bags Required:", bags)
    print("Free Tiffins:", free_tiffins)
    print("Paid Tiffins:", paid_tiffins)
    print("Food Amount: ₹", food_total)
    print("Delivery Charge: ₹", delivery_charge)
    print("Lucky Draw Value:", round(lucky_value, 2))
    print("Discount Applied:", discount_status)
    print("Discount: ₹", discount)
    print("--------------------------------")
    print("Final Total: ₹", total)
    print("================================")
