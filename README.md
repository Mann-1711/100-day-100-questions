# Day 84 – Linear Search in an Array

## Problem Statement
Write a Python program to search for a given element in an array using the Linear Search algorithm. If the element is found, display its value and index; otherwise, display a not-found message.

## File
`day84_linear_search_in_array.py`

## Concepts Used
- Python `array` module
- Arrays and `append()`
- `for` loops
- Conditional statements (`if`)
- Array indexing
- Boolean variables (`True` and `False`)
- `break` statement
- Linear Search algorithm

## Logic
1. Take the number of elements from the user.
2. Create an integer array and store the entered values.
3. Ask the user for the element to search.
4. Initialize a Boolean variable `found = False`.
5. Traverse the array using a `for` loop and `range(len(ar))`.
6. Compare each element with the search value.
7. If a match is found:
   - Set `found = True`.
   - Store the current index.
   - Use `break` to stop searching.
8. After the loop, display the element and its index if found; otherwise, display a not-found message.

## Code
```python
from array import array

n = int(input("Enter number of elements in array: "))
ar = array('i', [])

for i in range(1, n + 1):
    n1 = int(input("Enter any number: "))
    ar.append(n1)

n2 = int(input("Enter number you want to check in an array: "))

found = False

for i in range(len(ar)):
    if ar[i] == n2:
        found = True
        index = i
        break

if found == True:
    print("Found:", n2, "at index", index, ".")
else:
    print("Number not found in array.")
```

## Example Output
```text
Enter number of elements in array: 5
Enter any number: 10
Enter any number: 20
Enter any number: 30
Enter any number: 40
Enter any number: 50
Enter number you want to check in an array: 30

Found: 30 at index 2.
```

## Complexity Analysis
- **Best Case:** O(1) – The element is found at the first index.
- **Worst Case:** O(n) – The element is at the last index or is not present.
- **Space Complexity:** O(1) – Only a constant amount of extra search space is used.

## Key Learning
Learned how Linear Search checks array elements sequentially, how Boolean flags track search results, how indexing identifies an element's position, and how `break` stops unnecessary iterations.

## Progress
**Day 84 / 100** – Python Programming Challenge
