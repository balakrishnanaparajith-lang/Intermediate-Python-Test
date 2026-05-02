class Library:
    def __init__(self):
        self.books = {}
    def add_book(self):
        title = input("Enter book title ")
        author = input("Enter author name ")
        self.books[title] = author
        print(f"Book '{title}' added.")
    def remove_book(self):
        title = input("Enter the title of the book to remove: ")
        if title in self.books:
            del self.books[title]
            print(f"Book '{title}' removed.")
        else:
            print("Book not found.")
    def search_book(self):
        title = input("Enter the title to search: ")
        if title in self.books:
            print(f"Found: {title} → {self.books[title]}")
        else:
            print("Book not found.")
    def display_all(self):
        if not self.books:
            print("No books in the library.")
        else:
            print("Library Books:")
            for title, author in self.books.items():
                print(f"{title} → {author}")
lib = Library()
while True:
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book")
    print("4. Display All Books")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        lib.add_book()
    elif choice == "2":
        lib.remove_book()
    elif choice == "3":
        lib.search_book()
    elif choice == "4":
        lib.display_all()
    elif choice == "5":
        print("Exiting program.")
        break
    else:
        print("Invalid choice.")
