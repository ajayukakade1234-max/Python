def sumofDigits(num):
    total = 0
    while num > 0:
        digit =  num % 10
        total += digit
        num //= 10

    return total

n = int(input("Enter a number:"))
result = sumofDigits(n)
print("sum of Digits of",n,"is",result)


