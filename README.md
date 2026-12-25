# Day 90 – Merge Two Arrays into One

## Problem Statement
Write a Python program to merge two arrays into a single array using loops and the `append()` method.

## File
`day90_merge_two_arrays.py`

## Concepts Used
- Python arrays (`array` module)
- For loops
- Array traversal
- `append()` method
- Multiple arrays
- Sequential data insertion

## Logic
1. Take the number of elements for the first array.
2. Create and fill the first array.
3. Take the number of elements for the second array.
4. Create and fill the second array.
5. Create a third empty array to store the merged result.
6. Traverse the first array and append each element to the third array.
7. Traverse the second array and append each element to the third array.
8. Print the merged array.

## Code

```python
from array import array

n1 = int(input("Enter number of elements for array a: "))
a = array('i', [])

n2 = int(input("Enter number of elements for array b: "))
b = array('i', [])

for i in range(1, n1 + 1):
    n = int(input("Enter any number: "))
    a.append(n)

for i in range(1, n2 + 1):
    n = int(input("Enter any number: "))
    b.append(n)

c = array('i', [])

for char in a:
    c.append(char)

for char in b:
    c.append(char)

print(c)
```

## Example Output

```text
Enter number of elements for array a: 3
Enter number of elements for array b: 3

Array a: [10, 20, 30]
Array b: [40, 50, 60]

Merged Array: [10, 20, 30, 40, 50, 60]
```

## Complexity Analysis
- **Time Complexity:** O(n + m) – Each element from both arrays is visited once.
- **Space Complexity:** O(n + m) – A third array stores all merged elements.

## Key Learning
Learned how to merge two arrays into one using separate loops and the `append()` method without relying on built-in merging methods.

---

**Progress: Day 90 / 100**
