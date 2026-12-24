# Day 89 – Remove Duplicate Elements from an Array

## Problem Statement
Write a Python program to remove duplicate elements from an array while preserving the original order of elements.

## File
`day89_remove_duplicates_from_array.py`

## Concepts Used
- Python arrays (`array` module)
- For loops
- Conditional statements
- `in` and `not in` operators
- Array traversal
- `append()` method

## Logic
1. Take the number of elements as input.
2. Store the elements in the original array.
3. Create a second empty array to store unique elements.
4. Traverse the original array.
5. Check whether each element already exists in the new array.
6. If it doesn't exist, append it.
7. Display the updated array.

## Code

```python
from array import array

n = int(input("Enter number of elements for array: "))
ar = array('i', [])

for i in range(1, n + 1):
    n1 = int(input("Enter any number: "))
    ar.append(n1)

print("Old Array:", ar)

bc = array('i', [])

for char in ar:
    if char not in bc:
        bc.append(char)

print("Updated Array:", bc)
```

## Example Output

```text
Enter number of elements for array: 6
Enter any number: 10
Enter any number: 20
Enter any number: 10
Enter any number: 30
Enter any number: 20
Enter any number: 40

Old Array: array('i', [10, 20, 10, 30, 20, 40])
Updated Array: array('i', [10, 20, 30, 40])
```

## Complexity Analysis
- **Time Complexity:** O(n²) – Membership checking takes linear time for each element.
- **Space Complexity:** O(n) – A second array stores unique elements.

## Key Learning
Learned how to remove duplicate elements using the `not in` operator and a second array while maintaining the original order.

---

**Progress: Day 89 / 100**
