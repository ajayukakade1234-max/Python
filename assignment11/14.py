def isSpy(num):
    temp = num
    s = 0 
    p = 1

    while temp > 0:
        digit = temp % 10
        s += digit
        p *= digit

    return  s == p

n = int(input("Enter a  number:"))

if isSpy(n):
    print("is a Spy Number.")
else:
    print("is not a spy Number.")
