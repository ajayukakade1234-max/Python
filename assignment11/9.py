def isDeficient(num):
    total = 0
    for i in range(1, num):
        if num % i == 0:
            total += i

    return total < num

n = int(input("Enter a number:"))
if isDeficient(n):
    print(n,"is a Deficient number.")

else:
    print(n, "is not a Deficient number.")

