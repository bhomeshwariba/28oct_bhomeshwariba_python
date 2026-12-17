students = ["Bhumi", "Riya", "Krish", "Het", "Veer", "Priya", "Rahul", "Neha"]

fees = [1500, 1800, 1200, 2000, 1000, 2200, 1600, 2500]

status = ["Paid", "Pending", "Paid", "Pending",
          "Paid", "Pending", "Paid", "Pending"]

fee_book = dict(zip(students, fees))

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

ledger = {}

for name, fee in fee_book.items():

    ledger[name] = {
        "fee": fee,
        "status": paid_status[name]
    }

print("========== TUITION LEDGER ==========")

for name, details in ledger.items():

    print(name, ":", details)

pending_amount = 0
paid_count = 0

for name, details in ledger.items():

    if details["status"] == "Pending":
        pending_amount += details["fee"]

    elif details["status"] == "Paid":
        paid_count += 1


print("\n========== SUMMARY ==========")

print("Total Pending Amount: ₹", pending_amount)

print("Students Who Paid:", paid_count)

print("=============================")
