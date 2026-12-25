# Question number 90:
# Write a program to merge two arrays into one.
from array import array
n1=int(input("Enter number of elements for array a:"))
a=array('i',[])
n2=int(input("Enter number of elements for array b:"))
b=array('i',[])
for i in range(1,n1+1):
    n=int(input("Enter any number:"))
    a.append(n)
for i in range(1,n2+1):
    n=int(input("Enter any number:"))
    b.append(n)
c=array('i',[])
for char in a:
    c.append(char)
for char in b:
    c.append(char)
print(c)