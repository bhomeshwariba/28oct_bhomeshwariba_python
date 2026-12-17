from late_days import issue_book, books_of

register = []

issue_book(register, "Bhumi", "Python Programming", 10)
issue_book(register, "Bhumi", "C++ Basics", 12)
issue_book(register, "Veer", "Web Development", 15)
issue_book(register, "Veer", "Database Management", 18)
issue_book(register, "Het", "Computer Networks", 20)

print("Bhumi's Books:", books_of(register, "Bhumi"))
print("Veer's Books:", books_of(register, "Veer"))
print("Het's Books:", books_of(register, "Het"))
