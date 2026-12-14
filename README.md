## Day 79 – Read and Print N Elements in an Array

### Problem Statement
Write a Python program to read `n` integer elements from the user, store them in an array, and print the complete array.

### File
`day79_read_and_print_array.py`

### Concepts Used
- Python arrays
- `array` module
- Array initialization
- For loop
- User input
- `append()` method
- Integer type code (`'i'`)

### Logic
1. Import the `array` module.
2. Create an empty integer array using `array('i', [])`.
3. Take the number of elements (`n`) as input.
4. Use a for loop to repeat the input process `n` times.
5. Take an integer input during each iteration.
6. Use `append()` to add the entered element to the array.
7. Print the complete array.

### Code
```python
from array import array

ar = array('i', [])
n = int(input("Enter any number: "))

for i in range(1, n + 1):
    a = int(input("Enter any term: "))
    ar.append(a)

print(ar)
```

### Example Output
```text
Enter any number: 4
Enter any term: 10
Enter any term: 20
Enter any term: 30
Enter any term: 40

array('i', [10, 20, 30, 40])
```

### Key Learning
- Python's `array` module allows storing elements of a specified data type.
- The type code `'i'` represents signed integers.
- `append()` adds a new element to the end of an array.
- A for loop can be used to take a fixed number of inputs.
- Unlike a regular Python list, an integer array stores elements of its specified type.

### Progress
**Day 79/100 – Completed**

