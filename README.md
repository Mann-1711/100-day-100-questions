# Day 86 – Find the Second Largest Element in an Array

## Problem Statement
Write a Python program to find the second largest distinct element in an array without using sorting or built-in maximum functions.

## File
`day86_second_largest_in_array.py`

## Concepts Used
- Python `array` module
- Arrays and `append()`
- `for` loops
- Conditional statements (`if-elif-else`)
- Array indexing
- Comparison operators
- Boolean-style sentinel values (`None`)
- Variable updates

## Logic
1. Take the number of elements from the user.
2. Create an integer array and store the entered values.
3. Check whether the array contains at least two elements.
4. Initialize `largest` with the first array element and `second_largest` with `None`.
5. Traverse the array:
   - If the current element is greater than `largest`, move the previous largest into `second_largest` and update `largest`.
   - Otherwise, if the current element is smaller than `largest` and greater than `second_largest` (or no second largest exists), update `second_largest`.
6. After traversal, check whether a second distinct largest element exists.
7. Display the result or an appropriate message.

## Code
```python
from array import array

n = int(input("Enter number of elements: "))
ar = array('i', [])

for i in range(1, n + 1):
    n1 = int(input("Enter any number: "))
    ar.append(n1)

if n < 2:
    print("Not enough elements.")
else:
    largest = ar[0]
    second_largest = None

    for char in ar:
        if char > largest:
            second_largest = largest
            largest = char

        elif char < largest and (second_largest is None or char > second_largest):
            second_largest = char

    if second_largest is None:
        print("No second distinct largest element.")
    else:
        print("Second largest:", second_largest)
```

## Example Output
```text
Enter number of elements: 5
Enter any number: 10
Enter any number: 45
Enter any number: 20
Enter any number: 80
Enter any number: 60

Second largest: 60
```

## Complexity Analysis
- **Time Complexity:** O(n) – Each element is checked once.
- **Space Complexity:** O(1) – Only two variables are used for tracking the largest values, excluding the input array.

## Key Learning
Learned how to find the second largest distinct element using a single traversal, maintain two largest values, handle negative numbers, and use `None` to represent the absence of a second largest element.

## Progress
**Day 86 / 100** – Python Programming Challenge
