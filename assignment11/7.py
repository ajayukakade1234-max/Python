def reverseNumber(num):
    rev = 0
    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num //= 10
    return rev

n = int(input("Enter a number:"))

result = reverseNumber(n)

print("Reverse of ",n, "is", result)
