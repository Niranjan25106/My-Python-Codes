#With using third variable

a = int(input("Enter a value:"))
b = int(input("Enter b value:"))
t = a
a = b
b = t

print(a)
print(b)

#Without using third variable

a = int(input("Enter a value:"))
b = int(input("Enter b value:"))
a,b = b,a

print(a)
print(b)