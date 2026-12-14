def isDuck(num):
    s = str(num)
    if s[0] == '0':
        return False
    else:
        return '0' in s[1:]

n = input("Enter a number:")
if isDuck(n):
    print(n, "is a duck number.")
else:
    print(n, "is not a duck number.")
