from add import add_student
from view import view_students
from average import average_marks
from topper import topper

def main():
    students=[]

    while True:
        print("1 Add Student")
        print("2 View Students")
        print("3 Average Marks")
        print("4 Topper")
        print("5 Exit")

        choice=input("Choice: ")

        if choice=="1":
            add_student(students)

        elif choice=="2":
            view_students(students)

        elif choice=="3":
            average_marks(students)

        elif choice=="4":
            topper(students)

        elif choice=="5":
            break

        else:
            print("Invalid")

main()