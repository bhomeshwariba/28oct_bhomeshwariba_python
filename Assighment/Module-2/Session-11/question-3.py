import math
import random

order_id = random.randint(1000, 9999)

print("Order ID: TF-" + str(order_id))

lucky_value = random.random()

print("Lucky Draw Value:", round(lucky_value, 2))

if lucky_value < 0.2:
    discount = 50
    print("Discount Applied: Yes")
    print("You won ₹50 discount!")
else:
    discount = 0
    print("Discount Applied: No")
    print("Better luck next time!")

print("Discount Amount: ₹", discount)