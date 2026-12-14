def avg_marks():
    total = 0
    i = 1
    while i <= 5:
        mark = float(input(f"Enter marks of subject {i}: "))
        total += mark
        i += 1
        return total / 5

print("Average =",avg_marks())
    

