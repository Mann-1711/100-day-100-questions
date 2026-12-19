# Day 85 – Reverse the Elements of an Array

## Problem Statement
Write a Python program to accept `n` integers in an array and reverse the order of its elements without using built-in reverse functions.

## File
`day85_reverse_elements_of_array.py`

## Concepts Used
- Python `array` module
- Arrays and `append()`
- `for` loops
- `range()` function
- Array indexing
- Backward traversal

## Logic
1. Take the number of elements from the user.
2. Create two empty integer arrays: `ar` and `ar2`.
3. Accept the elements and store them in the original array `ar`.
4. Traverse the original array backwards using `range(len(ar)-1, -1, -1)`.
5. Access each element using its index.
6. Append each element to the second array `ar2`.
7. Display the reversed array.

## Code
```python
from array import array

n = int(input("Enter number of elements in array: "))

ar = array('i', [])
ar2 = array('i', [])

for a in range(1, n + 1):
    nw = int(input("Enter any number: "))
    ar.append(nw)

for i in range(len(ar) - 1, -1, -1):
    ar2.append(ar[i])

print(ar2)
```

## Example Output
```text
Enter number of elements in array: 5
Enter any number: 10
Enter any number: 20
Enter any number: 30
Enter any number: 40
Enter any number: 50

array('i', [50, 40, 30, 20, 10])
```

## Complexity Analysis
- **Time Complexity:** O(n) – Each element is visited exactly once during reverse traversal.
- **Space Complexity:** O(n) – A second array stores the reversed elements.

## Key Learning
Learned how to traverse an array backwards using the `range()` function with a negative step, access elements through indexing, and construct a reversed array using `append()` without built-in reverse functions.

## Progress
**Day 85 / 100** – Python Programming Challenge
