def cube_num(n):
    i = 1
    cube = 0
    while i <= 1:
        cube = n * n * n
        i += 1
        return cube

num = int(input("Enter a number:"))
print("cube=",cube_num(num))
