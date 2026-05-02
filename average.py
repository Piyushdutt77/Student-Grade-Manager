def average_marks(students):
    if len(students)==0:
        print("No data")
        return

    total=0
    for s in students:
        total=total+s["marks"]

    avg=total/len(students)
    print("Average:",avg,"\n")