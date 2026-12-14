num1 = int(input("Enter the num1:"))
num2 = int(input("Enter the num2:"))
num3 = int(input("Enter the num3:"))
def maxNo(num1, num2,num3):
    if num1>num2 and num1>num3:
        return num1
    elif num2>num3:
        return num2
    elif num3>num2:
        return num3
    else:
        print("The all values are equal:")

print(maxNo(num1,num2,num3))
