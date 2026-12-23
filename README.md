# Day 88 – Sort an Array in Ascending Order (Bubble Sort)

## Problem Statement
Write a Python program to sort the elements of an array in ascending order using the Bubble Sort algorithm.

## File
`day88_bubble_sort.py`

## Concepts Used
- Python arrays (`array` module)
- Nested loops
- Conditional statements
- Array indexing
- Swapping elements
- Bubble Sort algorithm

## Logic
1. Take the number of elements as input.
2. Store the elements in an integer array.
3. Use an outer loop to control the number of sorting passes.
4. Use an inner loop to compare adjacent elements.
5. If the current element is greater than the next element, swap them.
6. Repeat until the array is sorted.
7. Display the sorted array.

## Example Output
```text
Enter total number of elements of array: 5
Enter any number: 50
Enter any number: 20
Enter any number: 40
Enter any number: 10
Enter any number: 30

Sorted array: array('i', [10, 20, 30, 40, 50])
```

## Complexity Analysis
- **Time Complexity:** O(n²) – Average and worst case.
- **Space Complexity:** O(1) – Constant auxiliary space.
- **Best Case:** O(n²) in the basic implementation.

## Key Learning
Learned how Bubble Sort works by repeatedly comparing adjacent elements and swapping them when they are in the wrong order.

---

**Progress: Day 88 / 100**
