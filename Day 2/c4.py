#menu driven program decimal to binary,decimal to octal,decimal to hexa,exit

print("1. decimal to binary")
print("2. decimal to octal")
print("3. decimal to hexa")
print("4. exit")

choice = int(input("Enter your choice:"))

while(choice != 4):
    if choice == 1:
        print("you have choose decimal to binary")
        break
    elif choice == 2:
        print("you have choose decimal to octal")
        break
    elif choice == 3:
        print("you have choose decimal to hexa")
        break
    else:
        print("Invalid choice")


    
