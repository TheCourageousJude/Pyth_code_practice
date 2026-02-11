class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.available = True

    def borrow_book(self):
        if self.available:
            self.available = False
            print("Book borrowed.")
        else:
            print("The book you're finding is currently unavailable. Try again later.")

    def return_book(self):
        if not self.available:
            self.available = True
            print("Book returned.")
        else:
            print("The book was already available. If lost, please contact the librarian.")

    def is_available(self):
        return self.available

    def display_info(self):
        print("\n== BOOK INFORMATION ==")
        print("\nTitle: ", self.title)
        print("\nAuthor: ", self.author)
        print("\nYear Published: ", self.year)
        print("Availability: ", "Available" if self.available else "Unavailable")

title = input("Enter the book's title: ")
author = input("Enter the book's AUTHOR: ")
year = input("Enter the book's PUBLICATION DATE: ")

book = Book(title, author, year)

while True:
    print("\nWelcome to the library. Please choose an option.")
    print("1. Borrow a book")
    print("2. Return a book")
    print("3. Display the book's information")
    print("4. Exit library")

    userchoice = input("Make your choice from (1-4): ")

    if userchoice == "1":
        book.borrow_book()
    elif userchoice == "2":
        book.return_book()
    elif userchoice == "3":
        book.display_info()
    elif userchoice == "4":
        break
    else:
         print("Please input valid choice.")


