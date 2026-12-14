def is_perfect(n):
    if n <= 0:
        return False

    i = 1 
    total = 0
    while i < n:
        if n % i == 0:
            total += i
        i += 1
    return total == n

num = int(input("Enter a number: "))
if is_perfect(num):
    print(num, "is a perfect number")
else:
    print(num, "is not a perfect number")

