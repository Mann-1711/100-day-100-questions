# Question number 87:
# Write a program to count the frequency of each element in an array.
from array import array
n = int(input("Enter number of elements in array: "))
ar = array('i', [])
for i in range(1, n + 1):
    num = int(input("Enter any number: "))
    ar.append(num)
frequency = {}
for num in ar:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
for num in frequency:
    print(num, "occurs", frequency[num], "times")