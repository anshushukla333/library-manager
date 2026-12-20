from models import Book, Member,Magazine,DVD # TODO: also import Magazine, DVD

book = Book("Python 101", 1, "A. Rao")

magazine = Magazine("Tech Monthly", 2, 45)
dvd = DVD("Python Tutorial", 3, 120)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)
# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)
# 2. Trigger the borrow-limit error
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)
except ValueError as e:
    print("Could not borrow:", e)
# 3. Return item successfully
try:
    fee = alice.return_item(book, days_late=3)
    print("Alice returned:", book.describe())
    print("Late fee: Rs", fee)
except ValueError as e:
    print("Could not return:", e)
# 4. Try returning an item not borrowed
try:
    fee = bob.return_item(book, days_late=2)
    print("Bob returned:", book.describe())
    print("Late fee: Rs", fee)
except ValueError as e:
    print("Could not return:", e)
# 5. Check availability and borrowed items
print("Book available:", book.is_available())
print("Alice's borrowed items:", alice.borrowed_titles())
print("Bob's borrowed items:", bob.borrowed_titles())
# 6. Polymorphism: one loop, no type checks
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))
# 7. Class attribute shared by all objects
print("Total items created:", Book.total_items)


# Prove encapsulation
try:
    print(book.__available)
except AttributeError as e:
    print("Private attribute access error:", e)
# Access availability using public method
print("Availability using method:", book.is_available())