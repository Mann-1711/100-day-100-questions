# Question number 79:
# Write a program to toggle the case of each character in a string.
str=input("Enter any string:")
str2=""
for char in str:
    i=ord(char)
    if i>=65 and i<=90:
        i=i+32
        a=chr(i)
        str2=str2+a
    elif i>=97 and i<=122:
         i=i-32
         b=chr(i)
         str2=str2+b
    else:
        str2=str2+char
print(str2)