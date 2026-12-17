students = ["Bhumi", "Riya", "Krish", "Het", "Veer", "Priya", "Rahul", "Neha"]

fees = [1500, 1800, 1200, 2000, 1000, 2200, 1600, 2500]

fee_book = dict(zip(students, fees))

print("========== TUITION FEE BOOK ==========")

for name, fee in fee_book.items():
    print(f"{name}: ₹{fee}")

status = ["Paid", "Pending", "Paid", "Pending",
          "Paid", "Pending", "Paid", "Pending"]

paid_status = {}

for i in range(len(students)):

    paid_status[students[i]] = status[i]

print("\n========== PENDING STUDENTS ==========")

for name, payment in paid_status.items():

    if payment == "Pending":
        print(name)

print("======================================")
