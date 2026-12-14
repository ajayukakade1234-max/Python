f = float(input("Enter fahrenheit:"))

toC = lambda f: (f-32)* 5/9

print("celsius =",toC(f))
