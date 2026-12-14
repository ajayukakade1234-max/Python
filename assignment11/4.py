def sumEvenDigits(num):
    total = 0
    while num > 0:
        digit = num % 10
        if digit % 2 == 0:
            total += digit

            num//= 10
    return total

n = int(input("Enter a number:"))

result = sumEvenDigits(n)

print("The sum of even digits from",n,"is",result)
