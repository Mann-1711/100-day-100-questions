# Day 91 – Sum of Even-Indexed and Odd-Indexed Elements

## Problem Statement
Write a Python program to calculate the sum of all elements at even indexes and odd indexes separately in an array.

## File
`day91_sum_even_odd_indexed_elements.py`

## Concepts Used
- Python arrays (`array` module)
- For loops
- `range()` function
- Array indexing
- Modulus operator (`%`)
- Conditional statements
- Accumulator variables

## Logic
1. Take the number of elements as input.
2. Store all elements in an array.
3. Initialize two variables for even-indexed and odd-indexed sums.
4. Traverse the array using its indexes.
5. Check whether the current index is divisible by 2.
6. If the index is even, add its element to the even sum.
7. Otherwise, add its element to the odd sum.
8. Display both sums separately.

## Code

```python
from array import array

n = int(input("Enter number of elements for array a: "))
a = array('i', [])

for i in range(1, n + 1):
    n1 = int(input("Enter any number: "))
    a.append(n1)

odd = 0
even = 0

for char in range(0, len(a)):
    if char % 2 == 0:
        num = a[char]
        even = num + even

    if char % 2 != 0:
        num = a[char]
        odd = num + odd

print("sum of all even-indexed elements:", even)
print("sum of all odd-indexed elements:", odd)
```

## Example Output

```text
Enter number of elements for array a: 5
Enter any number: 10
Enter any number: 15
Enter any number: 20
Enter any number: 25
Enter any number: 30

sum of all even-indexed elements: 60
sum of all odd-indexed elements: 40
```

## Complexity Analysis
- **Time Complexity:** O(n) – Each array element is visited once.
- **Space Complexity:** O(1) – Only two accumulator variables are used, excluding the input array.

## Key Learning
Learned the difference between an array's index and its value, and how to use indexing and the modulus operator to calculate separate sums.

---

**Progress: Day 91 / 100**
