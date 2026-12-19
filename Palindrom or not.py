#check palindrome using string

name = input("Enter a string:")
reverse = name[::-1] #reverse the string using slicing

if name == reverse:
    print("It is a palindrom")
else:
    print("It is not a palindrom")

#If equal → Palindrome.
#If not equal → Not Palindrome.

#--------------------------------------------------------------------------------------------------------------------------
#check palindrome using Number

num = int(input("Enter a number:"))
original = num
reverse = 0

while(num > 0):
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("It is a palindrome number")

else:
    print("It is not a palindrome number")

#------------------------------------------------------------------------------------------------------------------------
# 1)Understand the logic
# Let's take the number 121.

# Step	Calculation	 Result
#  1	121 % 10	  1
#  2	0 * 10 + 1	  1
#  3	121 // 10	  12
#  4	12 % 10	      2
#  5	1 * 10 + 2	  12
#  6	12 // 10	  1
#  7	1 % 10	      1
#  8	12 * 10 + 1	  121

#Finally, original = 121 and reverse = 121.
#Therefore, it is a palindrome number.
#-------------------------------------------------------------------------------------------------------------------------

# 2)Important concepts...
# % → Modulus (gets the last digit).
# // → Floor division (removes the last digit).
# while → Repeats while the condition is true.
# if → Checks whether two numbers are equal.

