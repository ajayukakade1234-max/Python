def check_eligibility():

    age = int(input("Enter age:, "))

    weight = float(input("Enter weight:, "))

    hb = float(input("Enter hb:, "))

    if 18 <= age <=  65 and weight > 50 and hb > 12.5:

        print( "Eligible for blood donation")

    else:

        print( "Not Eligible for blood donation")

check_eligibility()

