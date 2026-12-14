def isNeon(num):
    sq = num * num
    total = 0

    while sq > 0:
        digit = sq % 10
        total += digit
        sq //= 10
    return total == num

n = int(input("Enter a number: "))
if isNeon(n):
    print(n, "is a Neon number.")
else:
    print(n, "is not a Neon  number.")

