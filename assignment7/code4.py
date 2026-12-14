def calculate_tax(income):
    if income <= 250000: tax = 0

    elif income <= 500000: tax = (income - 250000) * 0.05

    elif income <= 1000000: tax = (250000 * 0.05) + (income - 500000)       * 20
    else:
        tax = (250000 *0.05) +(500000 * 0.20) +(income -1000000) *0.30      
        return tax

income = float(input("Enter income:"))
tax  = calculate_tax(income)
print("Tax to be paid:", tax)
