"""
Library Inventory Manager - Pythonic Version
Author: <Rashi sharma>
Date: <7-12-2025>

Features:
- Add book
- Issue book
- Return book
- Search (title / ISBN)
- Display all books
- Save/load catalog from JSON
- Clean Pythonic OOP implementation
"""

import json
from pathlib import Path


# ------------------------------------------------------------------
# BOOK CLASS
# ------------------------------------------------------------------
class Book:
    """Represents a single book in the library."""

    def __init__(self, title, author, isbn, status="available"):
        self.title = title
        self.author = author
        self.isbn = str(isbn)
        self.status = status  # available / issued

    def is_available(self):
        return self.status == "available"

    def issue(self):
        if not self.is_available():
            raise ValueError("Book already issued.")
        self.status = "issued"

    def return_book(self):
        if self.is_available():
            raise ValueError("Book is not issued.")
        self.status = "available"

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "status": self.status
        }

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) - {self.status}"


# ------------------------------------------------------------------
# LIBRARY INVENTORY CLASS
# ------------------------------------------------------------------
class LibraryInventory:
    """Handles all operations on the book collection."""

    def __init__(self, file_path="catalog.json"):
        self.file_path = Path(file_path)
        self.books = []
        self.load_catalog()

    # -------------------------------
    # CATALOG SAVE / LOAD
    # -------------------------------
    def save_catalog(self):
        data = [book.to_dict() for book in self.books]
        self.file_path.write_text(json.dumps(data, indent=2))
        print("\nCatalog saved successfully.")

    def load_catalog(self):
        if not self.file_path.exists():
            print("No catalog found. Starting fresh.")
            return
        try:
            data = json.loads(self.file_path.read_text())
            self.books = [Book(**item) for item in data]
            print(f"Loaded {len(self.books)} books.")
        except Exception:
            print("Error reading catalog. Starting with empty library.")
            self.books = []

    # -------------------------------
    # BOOK OPERATIONS
    # -------------------------------
    def add_book(self, book):
        if any(b.isbn == book.isbn for b in self.books):
            print("A book with this ISBN already exists.")
            return False
        self.books.append(book)
        print("Book added successfully.")
        return True

    def search_title(self, title):
        title = title.lower()
        return [b for b in self.books if title in b.title.lower()]

    def search_isbn(self, isbn):
        return next((b for b in self.books if b.isbn == str(isbn)), None)

    def issue_book(self, isbn):
        book = self.search_isbn(isbn)
        if not book:
            print("Book not found.")
            return
        try:
            book.issue()
            print("Book issued.")
        except ValueError as e:
            print("Error:", e)

    def return_book(self, isbn):
        book = self.search_isbn(isbn)
        if not book:
            print("Book not found.")
            return
        try:
            book.return_book()
            print("Book returned.")
        except ValueError as e:
            print("Error:", e)

    def display_all(self):
        if not self.books:
            print("\nNo books in inventory.\n")
            return
        print("\n------- LIBRARY INVENTORY -------")
        for b in self.books:
            print(b)
        print("---------------------------------\n")


# ------------------------------------------------------------------
# CLI MENU
# ------------------------------------------------------------------
def main():
    inv = LibraryInventory()

    while True:
        print("\n=== LIBRARY INVENTORY MANAGER ===")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Search")
        print("5. View All Books")
        print("6. Save Catalog")
        print("7. Exit")

        choice = input("Enter choice: ").strip()

        # -----------------------------
        # MENU OPTIONS
        # -----------------------------
        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            inv.add_book(Book(title, author, isbn))

        elif choice == "2":
            isbn = input("Enter ISBN to issue: ")
            inv.issue_book(isbn)

        elif choice == "3":
            isbn = input("Enter ISBN to return: ")
            inv.return_book(isbn)

        elif choice == "4":
            s = input("Search by (1) Title or (2) ISBN: ")

            if s == "1":
                title = input("Enter title keyword: ")
                results = inv.search_title(title)
                print("\nSearch Results:")
                for b in results:
                    print(b)
            else:
                isbn = input("Enter ISBN: ")
                book = inv.search_isbn(isbn)
                print(book if book else "Not found.")

        elif choice == "5":
            inv.display_all()

        elif choice == "6":
            inv.save_catalog()

        elif choice == "7":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")


# ------------------------------------------------------------------
# RUN APP
# ------------------------------------------------------------------
if __name__ == "__main__":
    main()
