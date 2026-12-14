a , b = map(int, input("Enter two numbers seperated by space: ").split())

if a > b:
    print(f"{a} is the number between {a} & {b}")
else:
    print(f"{b} is the number between {a} & {b}")
