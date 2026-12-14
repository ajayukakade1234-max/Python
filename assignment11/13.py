def isArmstrong(num):
    temp = num
    digits = len(str(num))
    total = 0

    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp//= 10
    return total == num

n = int(input("Enter a number:"))
if  isArmstrong(n):
    print(n,"is an Armstrong Number.")
else:
    print(n, "is not an Armstrong Number.")
