# Electric bill
#7.633 cents for the first 1000 hours used
#9.259 cents for any hours used over 1000 hours.
hours= int(input("Enter the KW hours used: "))
if hours <= 1000:
    bill = (7.633/100)*hours
    print("The amount owed is: $", bill )
elif hours > 1000:
    bill2 = ((9.259/100)*(hours-1000)) + (7.633/100)* 1000
    print("The amount owed is: $", bill2)
else:
    print("An error occurred, the number you've entered needs to be greater than 0.")



