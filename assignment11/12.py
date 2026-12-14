from math import factorial
def isStrong(num):
    temp = num
    total = 0

    while temp > 0:
        digit = temp % 10
        total += factorial (digit)
        temp//= 10
    return total == num

n = int(input("Enter a number: "))

if isStrong(n):
    print(n,"is  a strong number")

else:

    print(n, "is not a strong number")
