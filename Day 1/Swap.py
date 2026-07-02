num1 = int(input("Enter Number 1: "))
num2 = int(input("Enter Number 2: "))

print("number 1: ",num1)
print("number 2: ",num2)

print("Method 1: swap by + and -")
num1 = num1 + num2
num2 = num1 - num2
num1 = num1 - num2

print("number 1: ",num1)
print("number 2: ",num2)

num1 = num1 + num2
num2 = num1 - num2
num1 = num1 - num2

print("Method 2: swap by * and /")
num1 = num1 * num2
num2 = num1 / num2
num1 = num1 / num2

print("number 1: ",int(num1))
print("number 2: ",int(num2))

num1 = num1 * num2
num2 = num1 / num2
num1 = num1 / num2

print("Method 3: Direct Method")

num1, num2 = num2, num1

print("number 1: ",int(num1))
print("number 2: ",int(num2))  

num1, num2 = num2, num1

print("Method 4: Using Bitwise")

num1 = int(num1) ^ int(num2);  
num2 = int(num1) ^ int(num2);  
num1 = int(num1) ^ int(num2);  

print("number 1: ",int(num1))
print("number 2: ",int(num2))