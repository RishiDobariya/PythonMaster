#1. lambda function that takes a number and return in square

square = lambda x: x**2
print(square(5))

#output:25

#2. write a lambda function that returns "Even" if a number is even, else "Odd"

is_even = lambda x: "Even" if x%2==0 else "Odd"
print(is_even(4))
print(is_even(5))

#output: even
#odd


#3. write lambda function convert  Celcius temperature to fahrenhit using the formula (C * 9/5 )+32

to_fah = lambda c: (c * 9/5) + 32
print(to_fah(12))

#output: 53.6


#4. write lambda using conditional expression to return the large of two numbers

maximum = lambda a,b: a if a>b else b
print(maximum(12,10))

#output: 12
