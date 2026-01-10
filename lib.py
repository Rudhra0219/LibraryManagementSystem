<<<<<<< HEAD
# Library Management System - Initial Setup

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        self.books.append({"title": title, "author": author})
        print(f"Book '{title}' by {author} added to library.")

    def display_books(self):
        if not self.books:
            print("No books in the library yet.")
        else:
            print("Books in Library:")
            for book in self.books:
                print(f"{book['title']} by {book['author']}")

    # Student Registration Module - Update
=======


if __name__ == "__main__":
    library = Library()
    library.add_book("The Great Gatsby", "F. Scott Fitzgerald")
    library.display_books()

    class Student:
       def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

       def display_info(self):
        print(f"Student Name: {self.name}, Roll No: {self.roll_no}")


if __name__ == "__main__":
    student1 = Student("Alice", "101")
    student1.display_info()

    # Login Feature - Update
>>>>>>> feature-branch

def login(username, password):
    # Dummy credentials for testing
    if username == "admin" and password == "1234":
        print("Login successful!")
    else:
        print("Invalid credentials!")

if __name__ == "__main__":
    # Test login
    login("admin", "1234")
    login("user", "abcd")

