# Question number 82:
# Write a program to find the largest and smallest element in an array.
from array import array
n=int(input("Enter number of element in array :"))
ar=array('i',[])
for i in range (1,n+1):
    n1=int(input("Enter any number :"))
    ar.append(n1)
if len(ar)==0:
    print("largest=0")
    print("smallest=0")
else:
 largest=ar[0]
 smallest=ar[0]
 for z in ar :
    if(z>largest):
        largest=z
    if(z<smallest):
        smallest=z
 print("largest=",largest)
 print("smallest=",smallest)