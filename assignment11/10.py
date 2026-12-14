def isAbundant(num):
    total = 0
    for i in range(1, num):
        if num % i == 0 :
            total += i

    return total > num

n = int(input("Enter a number:"))

if isAbundant(n):
    print(n,"is an abundant number.")
else:
    print(n, "is not an abundant number.")
