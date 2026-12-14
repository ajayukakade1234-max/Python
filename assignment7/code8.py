def number_category(num):
    if num == 0:
        return "Zero"

    elif num > 0:
        if num % 2 == 0:
            return "Positive Even"

        else:

            return "Positive Odd"
        else:

            if num % 2 == 0:

                return "Negative Even"
            else:
                 return "Negative odd"

print(number_category(-3))
            

