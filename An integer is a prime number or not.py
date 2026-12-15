#Check whether a number is prime or not

num = int(input("Enter a Number:"))

if num <= 1:
    print("Not a Prime number")

else:
    for i in range(2,num):
        if num % i == 0:
            print("Not a prime number")
            break
    else:
        print("Prime number")






