def topper(students):
    if len(students)==0:
        print("No data")
        return

    top=students[0]

    for s in students:
        if s["marks"]>top["marks"]:
            top=s

    print("Topper:",top["name"],top["marks"],"\n")