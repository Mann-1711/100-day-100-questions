# Question number 83:
# Write a program to count the number of even and odd elements in an array.
from array import array
n=int(input("Enter number of elements array:"))
ar=array('i',[])
for i in range(1,n+1):
    n1=int(input("Enter any number :"))
    ar.append(n1)
even=0
odd=0
for i in ar:
    if i%2==0:
        even+=1
    else:
        odd+=1
print("even=",even)
print("odd=",odd)
