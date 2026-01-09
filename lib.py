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

if __name__ == "__main__":
    library = Library()
    library.add_book("The Great Gatsby", "F. Scott Fitzgerald")
    library.display_books()
