# Question number 81:
# Write a program to find the sum and average of all elements in an array.
from array import array
n=int(input("Enter n:"))
ar=array('i',[])
total=0
for i in range(1,n+1):
    an=int(input("Enter any number:"))
    ar.append(an)
    total=total+an
l=len(ar)
print("sum=",total)
print("Average=",total/l)