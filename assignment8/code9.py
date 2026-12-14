def find_average(*args):
    total = sum(args)
    avg = total / len(args)
    return avg 

nums = input("Enter numbers seperated by space: ").split()
nums =[int(n) for n in nums]

print("Average =",find_average(*nums))

def outer():
    return"Hello,I'm the inner function!"
ans = outer()
print(ans)



