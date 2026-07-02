#fibbonacci series
#0 1 1 2 3 5 8 13 21 34

def fibbonacci(n):
    a = 0
    b = 1
    if n <= 0:
        print("Please enter a positive integer")
    elif n == 1:
        print(a)
    else:
        print(a, end=" ")
        for i in range(1, n):
            print(b, end=" ")
            c = a + b
            a = b
            b = c
            

