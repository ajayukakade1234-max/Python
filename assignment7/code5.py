def temperature_condition(temp):
    if temp < 0:
        return "Freezing  Cold"

    elif temp <= 10: return "Very Cold"

    
    elif temp <= 20: return "Cold"


    elif temp <= 30: return "Warm"


    elif temp <= 40: return "Very Hot"

    else:

        return "Extreme Heat"
print(temperature_condition(10))
