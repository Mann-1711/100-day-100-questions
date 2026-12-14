# Question number 80:
# Write a program to read n elements into an array and print them.
from array import array
ar=array('i',[])
n=int(input("Enter any number:"))
for i in range(1,n+1):
    a=int(input("enter any term:"))
    ar.append(a)
print(ar)