class library:
    def __init__(self):
        self.shelf = []
    def add_book(self):
        book = input("Enter task which you want to add\n").title()
        if book in self.shelf:
            print("This task already awailable here")
        else:
            self.shelf.append(book)
            print(f"{book} added your list successfully")
    def display_book(self):
        if len(self.shelf) == 0:
            print("Empty list")
        else:
            print("Your Tasks")
            for i,j in enumerate(self.shelf,1):
                print(f"{i}     {j}".center(70))
    def delete_book(self):
        book = input("Enter task name which you want to delete\n").title()
        if book not in self.shelf:
            print("Sorry this task is no awailable")
        else:
            index_number = self.shelf.index(book)
            del self.shelf[index_number]
            print(f"{book} deleted successfully")

a = library()
while True:
    user_choice = input("1 Add Task\n2 See All Tasks\n3 Delete Task\n4 Exit\nWhat would you want\n")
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