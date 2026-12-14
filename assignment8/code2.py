num = int(input("Enter the number: "))

def check_even_odd(num):

    if num % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"

print(check_even_odd(7))
