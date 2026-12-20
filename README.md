# Campus Library Manager
# library-manager
## Project Description

This is a simple Library Management System built using Python and OOP concepts.

The system manages Books, Magazines and DVDs. Members can borrow and return items. It also calculates late fees based on the type of item.

## OOP Concepts Used

- **Abstraction:** Used an abstract parent class called LibraryItem.
- **Inheritance:** Book, Magazine and DVD inherit common properties and methods from LibraryItem.
- **Encapsulation:** Used private attributes to manage item availability and borrowed items.
- **Polymorphism:** Each item type has its own implementation of the late_fee() method.
- **Exception Handling:** Used ValueError to handle invalid borrowing and returning operations.

## Questions and Answers

### 1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

I made LibraryItem an abstract class because Book, Magazine and DVD share some common properties and methods. I used @abstractmethod for late_fee() because each item has a different late fee. If DVD does not implement this method, Python will raise a TypeError when I try to create its object.

### 2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

When I try to access item.__available outside the class, Python raises an AttributeError because of double underscore name mangling. So instead of accessing it directly, I use is_available() to check whether an item is available or not.

### 3. What is the difference between LibraryItem.total_items and self.title?

LibraryItem.total_items is a class variable, so it is shared by all the library item objects. I use it to keep track of how many items have been created. self.title is an instance variable, which means every book, magazine or DVD can have its own title.

## How to Run

Run the project using:

```bash
python3 main.py
```

No external packages are required.
