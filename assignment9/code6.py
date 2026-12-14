def product_upto_n(n):
    product = 1
    i = 1
    while i<= n:
        product *= i
        i += 1
        return product

n = int(input("Enter the number: "))
print("product from 1 to",n, "=",product_upto_n(n))
