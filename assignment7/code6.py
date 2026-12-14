def classify_character(ch):
    if ch.isupper(): return "Uppercase Letter "

    elif ch.islower(): return "Lowercase Letter"

    elif ch.isdigit(): return "Digit"

    else:

        return "Special Character"

print(classify_character('G'))
