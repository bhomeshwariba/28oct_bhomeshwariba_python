import loan_days as lib

register = []

lib.issue_book(register, "Bhumi", "Python Programming", 1)
lib.issue_book(register, "Bhumi", "C++ Basics", 2)
lib.issue_book(register, "Veer", "Web Development", 3)
lib.issue_book(register, "Veer", "Database Management", 4)
lib.issue_book(register, "Het", "Computer Networks", 5)

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Issue book")
    print("2. Return book and show fine")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        member = input("Enter member name: ")
        title = input("Enter book title: ")
        issue_day = int(input("Enter issue day: "))

        lib.issue_book(register, member, title, issue_day)
        print("Book issued successfully!")

    elif choice == "2":
        issue_day = int(input("Enter issue day: "))
        return_day = int(input("Enter return day: "))

        late = lib.days_late(issue_day, return_day)
        fine = lib.fine_amount(late)

        print("Days Late:", late)
        print("Fine Amount: ₹", fine)

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")

