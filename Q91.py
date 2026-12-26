# Question number 91:
# Write a program to find the sum of all even-indexed and odd-indexed elements separately.
from array import array
n=int(input("Enter number of elements for array a:"))
a=array('i',[])
for i in range(1,n+1):
     n1=int(input("Enter any number:"))
     a.append(n1)
odd=0
even=0
for char in range (0,len(a)):
     if(char%2==0):
          num=a[char]
          even=num+even
     if(char%2!=0):
          num=a[char]
          odd=num+odd
print("sum of all even-indexed elements:",even)
print("sum of all odd-indexed elements:",odd)