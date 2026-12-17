items = ["Rice", "Wheat", "Sugar", "Milk", "Oil", "Salt", "Tea", "Biscuits"]

prices = [49.5, 42.75, 45, 30, 112.75, 20, 85, 25.5]

qty = [2, 3, 1, 2, 1, 2, 1, 4]

line_totals = []

total_gst = 0

print("========== KIRANA BILL ==========")

print("Item\t\tPrice\tQty\tAmount\tGST\tTotal")

for item, price, quantity in zip(items, prices, qty):

    amount = price * quantity

    gst = round(amount * 5 / 100, 2)

    final_amount = round(amount + gst, 2)

    line_totals.append(final_amount)

    total_gst = total_gst + gst

    print(f"{item}\t\t{price}\t{quantity}\t{amount}\t{gst}\t{final_amount}")

bill_total = round(sum(line_totals), 2)

total_gst = round(total_gst, 2)

print("=================================")

print("Total GST:", total_gst)

print("Bill Total:", bill_total)

print("=================================")
