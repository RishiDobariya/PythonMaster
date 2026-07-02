age = int(input("Enter your age:"))

if age<=5:
    print("Below age 5 then ticket is free")
elif age > 5 and age < 18:
    print("Ticket price is 10")
elif age > 18 and age < 64:
    print("Ticket price is 20")
elif age > 64:
    print("Senior citizon ticket price is 12")
else:
    print("Buy your ticket first")