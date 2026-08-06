class library:
    def __init__(self):
        self.shelf = []
    def add_book(self):
        book = input("Enter book which you want to add\n").title()
        if book in self.shelf:
            print("This book already awailable here")
        else:
            self.shelf.append(book)
            print(f"{book} added your shelf successfully")
    def display_book(self):
        if len(self.shelf) == 0:
            print("Empty shelf")
        else:
            print("Your books")
            for i,j in enumerate(self.shelf,1):
                print(f"{i}     {j}".center(70))
    def delete_book(self):
        book = input("Enter book name which you want to delete\n").title()
        if book not in self.shelf:
            print("Sorry this book is no awailable")
        else:
            index_number = self.shelf.index(book)
            del self.shelf[index_number]
            print(f"{book} deleted successfully")

a = library()
while True:
    user_choice = input("1 Add Book\n2 See All Books\n3 Delete Book\n4 Exit\nWhat would you want\n")
    if user_choice == "1":
        a.add_book()
    elif user_choice == "2":
        a.display_book()
    elif user_choice == "3":
        a.delete_book()
    elif user_choice == "4":
        print("You exit this")
        break
    else:
        print("Invalid choice")
    print()