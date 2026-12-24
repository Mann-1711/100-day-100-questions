# Question number 89:
# Write a program to remove duplicate elements from an array.
from array import array
n=int(input("Enter number of elements for array:"))
ar=array('i',[])
for i in range (1,n+1):
    n1=int(input("Enter any number:"))
    ar.append(n1)
print("Old Array:",ar)
bc=array('i',[])
for char in ar:
    if char not in bc:
        bc.append(char)
print("Updated Array:",bc)
