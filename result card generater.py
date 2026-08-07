import pandas as pd
class result_card:
    def __init__(self):
        self.books = []
        self.total_no = []
        self.take_no = []
        self.condition = []
    def add_book(self):
        while True:
            try:
                number = int(input("Enter number of books\n"))
                break
            except ValueError:
                print("Please enter only number")
        for i in range(1,number):
        
            book = input(f"Enter {i} book name\n").title()
            while True:
                try:
                    total = int(input("Enter its total no\n"))
                    break
                except ValueError:
                    print("Please enter only number")
            while True:
                try:
                    take = int(input("Enter your take no\n"))
                    break
                except ValueError:
                    print("Please enter only number")
            if take < total//3:
                self.condition.append("Fail")
            else:
                self.condition.append("Pass")
            self.books.append(book)
            self.total_no.append(total)
            self.take_no.append(take)
    def enter_info(self,name,roll_no,school):
        self.name = name
        self.roll_no = roll_no
        self.school = school
    def display_result(self):
        print("----Your result----".center(70))
        print(f"""
        Name   :   {self.name}
        Roll No :  {roll_no}
        School  :  {self.school}
        """)
        result = pd.DataFrame({
            "Books" : self.books,
            "total no" : self.total_no,
            "Take no" : self.take_no,
            "condition" : self.condition
        })
        print(result)
        print(f"""
        Total no =   {sum(self.total_no)}
        Your gain no  = {sum(self.take_no)}
        """)
        if "Fail" in self.condition:
            print("You are fail".center(70))
        else:
            print("You passed this".center(70))


a = result_card()
name = input("Enter your name\n").title()
while True:
    roll_no = input("Enter your roll no\n")
    if not roll_no.isdigit():
        print("Please enter only digit")
    else:
        break
school = input("Enter your school name\n").title()
a.enter_info(name,roll_no,school)
a.add_book()
a.display_result()