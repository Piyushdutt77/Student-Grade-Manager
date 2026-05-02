def add_student(students):
    name=input("Enter name: ")
    marks=float(input("Enter marks: "))

    student={"name":name,"marks":marks}
    students.append(student)

    print("Student added")