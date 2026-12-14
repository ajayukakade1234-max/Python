char1 = input("Enter first character: ")
char2 = input("Enter second character: ")
ascii_sum = ord(char1) + ord(char2)
if ord(char1) % 2 != 0:
    print(ascii_sum)
else:
    print("sum is even")
