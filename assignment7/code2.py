def grade_evaluator():

    marks = int(input("Enter marks: "))

    if 90 <= marks <= 100:
        grade = "A+"

    elif 80 <= marks <= 89:
        grade = "A"

    elif 70 <= marks <= 79:
        grade = "B"

    elif 60 <= marks <= 69:
        grade = "C"

    elif 50 <= marks <= 59:
        grade = "D"

    else:
        grade = "Fail"

    print("Grade:",grade)

grade_evaluator()
