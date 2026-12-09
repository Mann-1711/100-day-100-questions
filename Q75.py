# Question number 75:
# Write a program to remove all spaces from a string.
str=input("Enter any string:")
new=""
for char in str:
    if char !=(" "):
        new=new+char
print(new)