def 
calculate_final_amount(purchase_amount):
    if purchase_amount < 1000:
        discount = 0

    elif purchase_amount < 5000:
        discount = 5

    elif purchase_amount < 10000:
        discount = 10

    elif purchase_amount < 20000:
        discount = 20

    else:
        discount = 30

    final_amount = purchase_amount -(purchase_amount * discount / 100)
    return f"Discount Applied:{discount}%\nFinal Amount:
    {final_amount}"

print(calculate_final_amount(12000))
