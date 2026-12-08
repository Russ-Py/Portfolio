# This script detects an input and determines if it is a valid UPC number.

print("Please input a 12 digit number")
UPC = input()
sum = 0
# we're going to assume the user inputs a number

if len(UPC) != 12:
    print("This is not a valid upc code")

elif len(UPC) == 12:
    UPC = str(UPC)
    for i in range(12):
        if i%2 == 1:
            sum += 3*int(UPC[i])

        elif i%2 == 0:
            sum += int(UPC[i])

    if sum%10 == 0:
        print("This is a valid UPC number")

    else:
        print("This is not a valid UPC number")
