import math

x1=0
y1=0

x=int(input("Enter custemre x cordinate (0-20):"))
y=int(input("Enter custemre y cordinate (0-20):"))

if 0 <= x <= 20 and 0 <= y <= 20:
    distance = math.sqrt((x-x1)**2 + (y - y1)**2)
    print("Distance:", round(distance, 1),"km")

    if distance <= 5:
        print("Free delivery")
    else:
        print("Delivery charges applicable")
else:
    print("Please enter numbers between 0 and 20.")
