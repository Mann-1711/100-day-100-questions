# Day 87 – Count the Frequency of Each Element in an Array

## Problem Statement
Write a Python program to count how many times each distinct element appears in an array using a dictionary.

## File
`day87_frequency_of_each_element_in_array.py`

## Concepts Used
- Python `array` module
- Arrays and `append()`
- Python dictionaries
- Key-value pairs
- `for` loops
- `if-else` conditions
- Dictionary membership using `in`
- Increment operators (`+=`)

## Logic
1. Take the number of elements from the user.
2. Create an integer array and store the entered values.
3. Create an empty dictionary named `frequency`.
4. Traverse the array using a `for` loop.
5. For each element:
   - If the element already exists in the dictionary, increase its frequency by 1.
   - Otherwise, add it to the dictionary with an initial frequency of 1.
6. Traverse the dictionary and display each element with its frequency.

## Code
```python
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
```

## Example Output
```text
Enter number of elements in array: 6
Enter any number: 10
Enter any number: 20
Enter any number: 10
Enter any number: 30
Enter any number: 20
Enter any number: 10

10 occurs 3 times
20 occurs 2 times
30 occurs 1 times
```

## Complexity Analysis
- **Time Complexity:** O(n) average case – Each element is processed once, with average constant-time dictionary operations.
- **Space Complexity:** O(k) – The dictionary stores only distinct elements, where k is the number of unique elements.

## Key Learning
Learned how to use dictionaries to count the frequency of elements, check whether a key already exists, update values, and efficiently identify repeated elements in an array.

## Progress
**Day 87 / 100** – Python Programming Challenge
