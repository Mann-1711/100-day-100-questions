# Quuestion number 78:
# Write a program to replace all occurrences of a character with another character in a string.
str=input("Enter any string:")
c1=input("Enter any character:")
c2=input("Enter replaceable character:")
bc=""
for char in str:
    if char==c1:
        bc=bc+c2
    else:
        bc=bc+char
print(bc)
