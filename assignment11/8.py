def isPalindrome(num):
    temp = num
    rev = 0
    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp //= 10
    return rev == num

n = int(input("Enter a number:"))

if isPalindrome(n):
    print(n,"is a palindrome number.")

else:

    print(n, "is not a palindrome number.")

