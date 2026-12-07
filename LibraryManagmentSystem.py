import pandas as pd
import os
 
class Library():
    def __init__(self) -> None:
        chance = input("Do you save your previous data\n").lower()
        if(chance == "yes" or chance == "ok"):
            pass
        else:   
            df = pd.DataFrame(columns=["Books", "Writer", "Shelf No"])
            Student_data = pd.DataFrame(
            columns=["Student", "Books","Writer", "Shelf No","Date"])
            df.to_csv("LibraryDetails.csv", index=False)
            Student_data.to_csv("StudentDetails.csv", index=False)
        
    def DataCollect(self,Name,Writer,shelf_No):
        if(os.path.exists("LibraryDetails.csv")):
            source = pd.read_csv("LibraryDetails.csv")
            new_row = pd.DataFrame([{"Books":Name,"Writer":Writer,"Shelf No":shelf_No}])
            source =  pd.concat([source,new_row],ignore_index = True)
            source.to_csv("LibraryDetails.csv",index=False)
            print("Yout data entered successfully")
        else:
            print("You have no file")

    def GiveBookToStudent(self,StudentName,date,Books,writers,shelf_No):
        if(os.path.exists("LibraryDetails.csv") and os.path.exists("StudentDetails.csv")):
            source = pd.read_csv("LibraryDetails.csv")
            student_data = pd.read_csv("StudentDetails.csv")

            ind = source.index[source["Books"]==Books]
            source = source.drop(ind)

            new_row = pd.DataFrame([{"Student":StudentName,"Books":Books,"Writer":writers, "Shelf No":shelf_No,"Date":date}])
            student_data = pd.concat([student_data,new_row],ignore_index = True)
            student_data.to_csv("StudentDetails.csv",index=False)
            source.to_csv("LibraryDetails.csv",index=False)
            print(f"Give book to the {StudentName} successfully")
        else:
            print("You have no file")

    def TakeBookToStudent(self,StudentName,Books,writer,shelf_No):
        if(os.path.exists("LibraryDetails.csv") and os.path.exists("StudentDetails.csv")):
            source = pd.read_csv("LibraryDetails.csv")
            student_data = pd.read_csv("StudentDetails.csv")
            new_row = pd.DataFrame([{"Books":Books,"Writer":writer,"Shelf No":shelf_No}])

            source = pd.concat([source,new_row], ignore_index=True)

            ind = student_data.index[student_data["Books"]==Books]
            student_data = student_data.drop(ind)

            student_data.to_csv("StudentDetails.csv",index=False)
            source.to_csv("LibraryDetails.csv",index=False)
            print(f"Book gain from {StudentName} Successfully")
        else:
            print("You have no file")

if __name__ == '__main__':
    l = Library()
    while True:
        UserInput = input(
        """
        1 Enter Data
        2 Give Book To Student
        3 Take Book To Student
        4 See All Records
        5 Exit
         
        Enter your choice :
            """)
        if(UserInput == "1"):
            print("Enter Book Details".center(75))
            Name = input("Enter book name\n").title()
            Writer = input("Enter writer name\n").title()
            shelf_No = input("Enter its shelf number\n")
            l.DataCollect(Name,Writer,shelf_No)

        elif(UserInput=="2"):
            print("Give book to student".center(75))
            StudentName = input("Enter Student name\n").title()
            Books = input("Enter book name\n").title()
            writers = input("Enter writer name\n").title()
            date = input("Enter data\n").title()
            shelf_No = input("Enter shelf number\n")
            l.GiveBookToStudent(StudentName,date,Books,writers,shelf_No)
        
        elif(UserInput=="3"):
            print("Take book to Student".center(75))
            StudentName = input("Enter Student name\n").title()
            Books = input("Enter book name\n").title()
            writer = input("Enter writer name\n").title()
            shelf_No = input("Enter shelf number\n")
            l.TakeBookToStudent(StudentName,Books,writer,shelf_No)

        elif(UserInput=="4"):
            p = pd.read_csv("LibraryDetails.csv")
            q = pd.read_csv("StudentDetails.csv")
            print("----For Whole Library----".center(75))
            print()
            if(len(p)==0):
                print("Here is no data please enter your data")
            else:
                print(p.to_string(index=False))
            print()
            print("----For Student---".center(75))
            print()
            if(len(q)==0):
                print("Here is no data please enter your data")
            else:
                print(q.to_string(index=False))

        elif(UserInput=="5"):
            print("Bye")
            print("Your data is saved")
            break
        else:
            print("Invalid Opreation")
