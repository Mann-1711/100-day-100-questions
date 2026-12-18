# Question number 84:
# Write a program to search for an element in an array (linear search).
from array import array
n=int(input("Enter number of element in array :"))
ar=array('i',[])
for i in range (1,n+1):
    n1=int(input("Enter any number :"))
    ar.append(n1)
n2=int(input("Enter number you want to check in an array :"))
found=False
for i in range(len(ar)):
    if ar[i] == n2:
        found = True
        index = i
        break
if found==True:
    print("Found:",n2,"at index",i,".")
else:
    print("Number not found in array.")