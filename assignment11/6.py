def printEvenOddSquare(num):
    while num > 0:
        digit = num % 10
        if digit % 2 == 0:
            print("digit, end=",)
        else:
            print(digit * digit,end=",")

            num //= 10

n = int(input("Enter a number:"))
printEvenOddSquare(n)
