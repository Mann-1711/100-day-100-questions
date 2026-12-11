# Question number 77:
# Write a program to find the first non-repeating character in a string.
str=input("Enter any string:")
bc={}
for char in str:
    if char in bc:
        bc[char]+=1
    else:
        bc[char]=1
for char in bc:
        if bc[char]==1:
            print("This str is:",char,"first non-repeating character in a string.")
            break
