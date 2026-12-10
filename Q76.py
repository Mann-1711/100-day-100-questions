# Question number 76:
# Write a program to check whether two strings are anagrams of each other.
str1=input("Enter any string:")
str2=input("Enter any other string:")
l2=sorted(str1)
l1=sorted(str2)
if l1==l2:
    print("These two strings are anagrams of each other.")
else:
     print("These two strings are not anagrams of each other.")