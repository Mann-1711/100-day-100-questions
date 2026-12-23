# Question number 88:
# Write a program to sort an array in ascending order (bubble sort).
from array import array
n=int(input("Enter total number of elements of array:"))
ar=array('i',[])
for i in range (1,n+1):
    e=int(input("Enter any number:"))
    ar.append(e)
for i in range(1,n-1):
    for j in range(1,n-i-1):
     if ar[j] > ar[j+1]:
      temp = ar[j]
      ar[j] = ar[j+1]
      ar[j+1] = temp
print("Sorted array:", ar)
