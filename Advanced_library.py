class Book:
    def __init__(self,book):
        self.book = book
    def show_details_book(self):
        print("Books available in the library are:")
        for book in self.book:
            print(book)
    def search_book(self,book):
        if book in self.book:
            print(f"The book {book} is available in the library")
        else:
            print(f"The book {book} is not available in the library")
    def borrow_book(self,book,member_name):
        if book in self.book:
            self.book.remove(book)
            print(f"The book {book} has been borrowed by {member_name}")
        else:
            print(f"The book {book} is not available in the library")
    def return_book(self,book):
        self.book.append(book)
        print(f"The book {book} has been returned to the library")
class Member(Book):
    def __init__(self,book,member_name,borrowed_books):
        super().__init__(book)
        self.member_name = member_name
        self.borrowed_books = borrowed_books
    def display_borrowed_books(self):
        # Display all borrowed books (aggregated)
        print("Books currently borrowed are:")
        if not self.borrowed_books:
            print("No books are currently borrowed.")
            return
        for book in self.borrowed_books:
            print(book)

    def borrow_book(self, book, member_name):
        # Ensure the member is registered
        if member_name not in self.member_name:
            print(f"The member {member_name} is not registered in the library")
            return
        # Check availability and move the book from available to borrowed
        if book in self.book:
            self.book.remove(book)
            self.borrowed_books.append(book)
            print(f"The book {book} has been borrowed by {member_name}")
        else:
            print(f"The book {book} is not available in the library")

    def return_book(self, book, member_name=None):
        # If the book is in the borrowed list, remove it and add back to available
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            self.book.append(book)
            who = f" by {member_name}" if member_name else ""
            print(f"The book {book} has been returned to the library{who}")
        else:
            print(f"The book {book} was not recorded as borrowed")
class Library(Member):
    def __init__(self,book,member_name,borrowed_books,overdue_books):
        Book.__init__(self,book)
        Member.__init__(self,book,member_name,borrowed_books)
        self.overdue_books = overdue_books
    def view_overdue_books(self):
        print("Overdue books are:")
        for book in self.overdue_books:
            print(book)
    def library_report(self):
        print("Library Report:")
        print(f"Total books available: {len(self.book)}{self.book}")
        print(f"Total members: {len(self.member_name)}{self.member_name}")
        print(f"Total borrowed books: {len(self.borrowed_books)}{self.borrowed_books}")
    def add_new_book(self,book):
        self.book.append(book)
        print(f"The book {book} has been added to the library")
    def register_new_member(self,member_name):
        self.member_name.append(member_name)
        print(f"The member {member_name} has been registered to the library")
    def remove_book(self,book):
        if book in self.book:
            self.book.remove(book)
            print(f"The book {book} has been removed from he library")
        else:
            print(f"The book {book} is already not available in the libray")
    def remove_member(self,member_name):
        if member_name in self.member_name:
            self.member_name.remove(member_name)
            print(f"The member {member_name} has been removed from the library")
        else:
            print(f"The member {member_name} is not registered in the library")
books = Book(["The Great Gatsby", "1984", "To Kill a Mockingbird", "Pride and Prejudice", "The Catcher in the Rye", "Python Basics" ,"Shah jo Risalo" ,"Rich Dad Poor Dad" ,"Atomic Habits" ,"The Alchemist"])
members = Member(books.book,["Alice", "Bob", "Charlie"],["1984","The Alchemist"])
library =Library(books.book,members.member_name,members.borrowed_books,["The Alchemist"])


#Menu-driven interface for the library management system
while True:
    print("======================================================")
    print("LIBRARY MANAGEMENT SYSTEM")
    print("======================================================")
    print("1. Show available books")
    print("2.Display All members")
    print("3.Search for a book")
    print("4.Borrow a book")
    print("5.Return a book")
    print("6.View Member's Borrowed Books")
    print("7.View Overdue Books")
    print("8.Library Report")
    print("9.Add New Book")
    print("10.Regester New Member")
    print("11.Remove a book")
    print("12.Remove a member")
    print("0.Exit")
    print("======================================================")
    choice = input("Enter your choice (0-12): ")
    if choice == '1':
        books.show_details_book()
    elif choice == '2':
        print("Members registered in the library are:")
        for member in members.member_name:
            print(member)
    elif choice == '3':
        book_to_search = input("Enter the name of the book to search:")  
        books.search_book(book_to_search)
    elif choice == '4':
        book_to_borrow = input("Enter the name of the book to borrow:")
        member_name = input("Enter your name:")
        # use members.borrow_book so borrowed_books list is updated
        members.borrow_book(book_to_borrow, member_name)
    elif choice == '5':
        book_to_return = input("Enter the name of the book to return:")
        member_name = input("Enter your name (optional, press enter to skip):")
        # call members.return_book which will move the book back to available if recorded as borrowed
        members.return_book(book_to_return, member_name if member_name.strip() else None)
    elif choice == '6':
        members.display_borrowed_books()
    elif choice == '7':
        library.view_overdue_books()
    elif choice == '8':
        library.library_report()
    elif choice == '9':
        new_book = input("Enter the name of the new book to add:")
        library.add_new_book(new_book)
    elif choice == '10':
        new_member = input("Enter the name of the new member to register:")
        library.register_new_member(new_member)
    elif choice == '11':
        book_to_remove = input("Enter the name of the book to remove:")
        library.remove_book(book_to_remove)
    elif choice =='12':
        member_to_remove = input("Enter the name of the member to remove:")
        library.remove_member(member_to_remove)
    elif choice == '0':
        print("Exiting the Library Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 0 and 12.")
    



