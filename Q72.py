# Question number 72:
# Write a program to convert a string to uppercase and lowercase without inbuilt case functions.
str=input("Enter any string value:")
low=""
upp=""
for char in str:
    i=ord(char)
    if i>=65 and i<=90:
        i=i+32
        a=chr(i)
        low=low+a
    else:
        low=low+char
for char in str:
        y=ord(char)
        if y>=97 and y<=122:
         y=y-32
         b=chr(y)
         upp=upp+b
        else:
            upp=upp+char
print(upp)
print(low) 