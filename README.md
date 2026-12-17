# Day 83 – Count Even and Odd Elements in an Array

## Problem Statement
Write a Python program to accept `n` integers in an array, separate the even and odd elements, and count how many even and odd numbers are present.

## File
`day83_count_even_odd_in_array.py`

## Concepts Used
- Python `array` module
- Arrays and `append()`
- `for` loops
- `if-else` conditions
- Modulus operator (`%`)
- Lists
- Counter variables

## Logic
1. Take the number of elements from the user.
2. Create an integer array and store the entered values.
3. Create two empty lists: one for even numbers and one for odd numbers.
4. Initialize `even_count` and `odd_count` to zero.
5. Traverse the array:
   - If `num % 2 == 0`, append it to the even list and increment `even_count`.
   - Otherwise, append it to the odd list and increment `odd_count`.
6. Display both lists and their respective counts.

## Code
```python
from array import array

n = int(input("Enter number of elements in array: "))
ar = array('i', [])

for i in range(1, n + 1):
    n1 = int(input("Enter any number: "))
    ar.append(n1)

even = []
odd = []

even_count = 0
odd_count = 0

for num in ar:
    if num % 2 == 0:
        even.append(num)
        even_count += 1
    else:
        odd.append(num)
        odd_count += 1

print("Even numbers:", even)
print("Odd numbers:", odd)
print("Even count:", even_count)
print("Odd count:", odd_count)
```

## Example Output
```text
Enter number of elements in array: 5
Enter any number: 10
Enter any number: 7
Enter any number: 4
Enter any number: 9
Enter any number: 12

Even numbers: [10, 4, 12]
Odd numbers: [7, 9]
Even count: 3
Odd count: 2
```

## Key Learning
Learned how to use the modulus operator to identify even and odd numbers, separate elements into lists, and use counter variables to track their frequency.

## Complexity
- **Time Complexity:** O(n), because each array element is checked once.
- **Space Complexity:** O(n), because the even and odd lists store the elements.

## Progress
**Day 83 / 100** – Python Programming Challenge
