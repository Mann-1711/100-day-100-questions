# Question number 86:
# Write a program to find the second largest element in an array.
from array import array
n=int(input("Enter number of elements for array:"))
ar=array('i',[])
for i in range (1,n+1):
    n1=int(input("Enter any number:"))
    ar.append(n1)
largest=0
second_largest=0
for char in ar:
    if(char>largest):
      second_largest=largest
      largest=char
    elif second_largest is None or char > second_largest:
     second_largest = char
if second_largest is None:
        print("No second distinct largest element.")
else:
        print("Second largest:", second_largest)
