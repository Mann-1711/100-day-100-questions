# Question number 71:
# Write a program to reverse a string.
str=input("Enter any string:")
rev=""
for i in str:
    rev=i+rev
print(rev)