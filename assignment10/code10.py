year = int(input("Enter year: "))

leap = lambda y:(y % 400 == 0) or (
        y % 4 == 0 and y % 100 != 0)

print("leap Year", leap(year))
