def view_students(students):
    if len(students)==0:
        print("No students")
        return

    print("Students:")
    for s in students:
        print(s["name"],s["marks"])
    print()