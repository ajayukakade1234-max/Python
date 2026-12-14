def check_voting_eligibility(age):
    if age >= 18:
        print( "Eligible for Voting")
    else:
        print ("Not Eligible for Voting")
age = int(input("Enter the age: "))
print(check_voting_eligibility(age))
