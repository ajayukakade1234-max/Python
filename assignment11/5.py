def isNiven(num):
        total = 0
        temp = num
    
        while temp > 0:
            digit = temp % 10
            total += digit
            temp//= 10

        if num % total == 0:
            return True
        else:
            return False

n = int(input("Enter a number:"))
if isNiven(n):        
    print(n,"is a Niven/Harshad Number.")
            
else:

    print(n,"is not a Niven/Harshad Number.")

    
        


