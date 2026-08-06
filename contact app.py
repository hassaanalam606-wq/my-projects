from time import sleep
class contact:
    def __init__(self):
        self.contact_list = set()
        self.contact_dict = {}
    def add_contact(self):
        phone__number = input("Enter phone number\n")
        if not phone__number.isdigit():
            print("Please enter only number")
        else:
            permission = input("What do you want to add his name\n1 Yes     2 No\n")
            if permission == "1":
                name = input("Enter his name\n").title()
                self.contact_dict[name] = phone__number
                print(f"{name} added your contact successfully")
            elif permission == "2":
                self.contact_list.add(phone__number)
                print(f"{phone__number} added your contact successfully")
            else:
                print("Invalid choice")
    def display_contact(self):
        print("Your contacts in name".center(70))
        if len(self.contact_dict) == 0:
            print("Here is no contact here".center(70))
        else:
            for i in self.contact_dict:
                print(f"{i}".center(70))
        print("Your contact in numbers".center(70))
        if len(self.contact_list) == 0:
            print("No contact here".center(70))
        else:
            for p in self.contact_list:
                print(f"{p}".center(70))
    def view_contact(self):
        name = input("Enter name or phone number which you want to view\n").title()
        if name in self.contact_list:
            print(f"{name}".center(70))
            see = ["Calling","Call Ended"]
            call = input("press 1 for call\n".center(70))
            if call == "1":
                for i in see:
                    print(f"\r{i}",end = "")
                    sleep(6)
            else:
                print("Invalid choice")
        elif name in self.contact_dict:
            print(f"{name}".center(70))
            print(f"{self.contact_dict[name]}".center(70))
            see = ["Calling","Call Ended"]
            call = input("press 1 for call\n".center(70))
            if call == "1":
                for i in see:
                    print(f"\r{i}",end = "")
                    sleep(6)
            else:
                print("Invalid choice")
        else:
            print("Sorry this contact is no awailable")
    def edit_contact(self):
        name = input("Enter contact name or phone number which you want to edit\n").title()
        if name in self.contact_dict:
            new_name = input("Enter his new name\n").title()
            del self.contact_dict[name]
            self.contact_dict[new_name] = name
            print(f"{new_name} edited successfully")
        elif name in self.contact_list:
            new_name = input("Enter his new name\n")
            self.contact_list.remove(name)
            print(f"{new_name} edited successfully")
        else:
            print("Sorry this contact is no awailable")
    def delete(self):
        name = input("Enter name or phone number which you want to delete\n").title()
        if name in self.contact_list:
            self.contact_list.remove(name)
            print(f"{name} deleted successfully")
        elif name in self.contact_dict:
            del self.contact_dict[name]
            print(f"{name} deleted successfully")
        else:
            print("Sorry this contact is no awailable")

a = contact()
while True:
    user_choice = input("1 Add Contact\n2 See All Contact\n3 Delete Contact\n4 Edit Contact\n5 View Contact\n6 Exit\nWhat do you want\n")
    if user_choice == "1":
        a.add_contact()
    elif user_choice == "2":
        a.display_contact()
    elif user_choice == "3":
        a.delete()
    elif user_choice == "4":
        a.edit_contact()
    elif user_choice == "5":
        a.view_contact()
    elif user_choice == "6":
        print("You exit this")
        break
    else:
        print("Invalid choice")
    print()