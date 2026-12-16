## Day 82 – Find the Largest and Smallest Element in an Array

### Problem Statement
Write a Python program to read `n` integer elements into an array and find the largest and smallest elements without using built-in `max()` and `min()` functions.

### File
`day82_largest_smallest_in_array.py`

### Concepts Used
- Python arrays
- `array` module
- For loops
- If statements
- Array indexing
- `len()` function
- Comparison operators
- Conditional logic
- Edge-case handling

### Logic
1. Import the array module.
2. Take the number of elements as input.
3. Create an empty integer array.
4. Use a for loop to collect and append all elements.
5. Check whether the array is empty using `len(ar) == 0`.
6. If empty, display an appropriate message.
7. Otherwise, initialize `largest` and `smallest` with the first array element.
8. Traverse the array using another for loop.
9. If the current element is greater than `largest`, update `largest`.
10. If the current element is smaller than `smallest`, update `smallest`.
11. Display both results.

### Code
```python
from array import array

n = int(input("Enter
