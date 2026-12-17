n = int(input("Enter the numbers of term:"))

a = 0
b = 1

print("Fibonacci series:")

for i in range(n):
    print(a, end=" ")

    c = a + b #c=1
    a = b #a=1
    b = c #b=1

#continue the loop n times with my number of terms
-------------------------------------------------------------------------------------------------------------------------
#Python code for the first 7 Fibonacci numbers.

a = 0
b = 1

print("fibonacci series:")

for i in range(7):
    print(a, end=" ")

    c = a + b
    a = b
    b = c
