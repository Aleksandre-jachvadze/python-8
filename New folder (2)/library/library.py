class Book:
    def __init__(self, title, author, isbn):
        self.title = title  # Book title
        self.author = author  # Book author
        self.isbn = isbn  # Book ISBN code

    def __str__(self):
        # String representation of the book
        return f"Title: {self.title}, Author: {self.author}, ISBN: {self.isbn}"


class Library:
    def __init__(self):
        self.books = []  # List to store books

    def add_book(self, book):
        # Add a book to the library
        self.books.append(book)
        print(f'Book "{book.title}" added successfully.')

    def remove_book(self, isbn):
        # Remove a book from the library by ISBN
        for book in self.books:
            if book.isbn == isbn:
                self.books.remove(book)
                print(f'Book "{book.title}" removed successfully.')
                return
        print("Book not found.")

    def search_books(self, keyword):
        # Search books by title or author
        results = [book for book in self.books if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower()]
        return results

    def view_books(self):
        # Display all books in the library
        if not self.books:
            print("Library is empty.")
        for book in self.books:
            print(book)


# --- Example usage ---
if __name__ == "__main__":
    lib = Library()

    book1 = Book("1984", "George Orwell", "12345")
    book2 = Book("To Kill a Mockingbird", "Harper Lee", "67890")

    # Add books
    lib.add_book(book1)
    lib.add_book(book2)

    # View all books
    print("\nAll books in library:")
    lib.view_books()

    # Search for books
    print("\nSearch for 'George':")
    for b in lib.search_books("George"):
        print(b)

    # Remove a book by ISBN
    lib.remove_book("12345")
    print("\nAll books after removal:")
    lib.view_books()
