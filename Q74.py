# Question number 74:
# Write a program to check whether a string is a palindrome.
str=input("Enter any string:")
bc=""
for char in str:
    bc=char+bc
if str==bc:
    print(" This string is a palindrome.")
else:
    print(" This string is not a palindrome.")