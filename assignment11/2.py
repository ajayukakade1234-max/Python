def countDigits(num):

    count = 0

    while num > 0:
        
        count += 1
        
        num //  10

    return count

n = int(input("Enter a number:"))

result = countDigits(n)

print(" count of digits is", result, "in",n)
