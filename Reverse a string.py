#Reverse a string using slicing

text = input("Enter a string:")

reverse = text[::-1]

print("Reversed string:",reverse)

------------------------------------------------------------------------------------------------------------------------
#Reverse a string using for loop

name = input("Enter a string:")
length = len(name)

print("Normal string:",end=" ")
for i in range(length):
    print(name[i],end=" ") #end=" " → Printing on the same line

print()

print("Reversed string:",end=" ")
for n in range(-1,(-length-1),-1): # -1 → Start from the last character.
    print(name[n],end=" ")         # (-length - 1) → Stop before the index beyond the first character.
                                   # -1 → Move backwards one step at a time.
    