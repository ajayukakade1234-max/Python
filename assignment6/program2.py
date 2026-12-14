angle1 = int(input("Enter first angle:"))
angle2 = int(input("Enter second angle:"))
angle3 = int(input("Enter third angle:"))
if angle1 + angle2 + angle3 == 180 and (angle1 == 90 or angle2 == 90 or angle3 == 90):
    print("It is a right angle triangle ")
else:
    print("It is not a right angle triangle ")

