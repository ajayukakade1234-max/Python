def printDigits(num):
    while num > 0:

        digit = num % 10

        print(digit, end=",")

        num = num // 10


n = int(input("Enter a number:"))
printDigits(n)




