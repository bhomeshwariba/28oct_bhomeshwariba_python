items = ["Rice", "Wheat", "Sugar", "Milk", "Oil", "Salt", "Tea", "Biscuits"]

prices = [149.5, 142.75, 45, 30, 212.75, 20, 185, 125.5]

qty = [2, 3, 1, 2, 1, 2, 1, 4]

line_totals = []
total_gst = 0

print("========== KIRANA BILL ==========")

for item, price, quantity in zip(items, prices, qty):

    amount = price * quantity
    gst = round(amount * 5 / 100, 2)
    final_amount = round(amount + gst, 2)

    line_totals.append(final_amount)
    total_gst += gst

    print(item, price, quantity, amount, gst, final_amount)

bill_total = round(sum(line_totals), 2)

print("\nTotal GST:", round(total_gst, 2))
print("Bill Total:", bill_total)

# Top 3 Costliest Items

print("\n====== TOP 3 COSTLIEST ITEMS ======")

costliest_items = list(zip(line_totals, items))

sorted_items = sorted(costliest_items, reverse=True)

for amount, name in sorted_items[:3]:
    print(name, ":", amount)

# Premium Items

premium_items = []

for item, price in zip(items, prices):
    if price > 100:
        premium_items.append(item)

premium_items.sort()

print("\n====== PREMIUM ITEMS ======")

for item in premium_items:
    print(item)

print("============================")




 


