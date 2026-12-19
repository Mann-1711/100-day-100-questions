# Questtion number 85:
# Write a program to reverse the elements of an array.
from array import array
n=int(input("Enter number of elements in array:"))
ar=array('i',[])
ar2=array('i',[])
for a in range(1,n+1):
    nw=int(input("Enter any number:"))
    ar.append(nw)
for i in range(len(ar)-1, -1, -1):
    ar2.append(ar[i])
print(ar2)