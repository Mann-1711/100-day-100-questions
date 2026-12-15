## Day 80 – Sum and Average of Array Elements

### Problem Statement
Write a Python program to read `n` integer elements into an array and calculate the sum and average of all its elements.

### File
`day80_sum_and_average_of_array.py`

### Concepts Used
- Python arrays
- `array` module
- For loop
- User input
- `append()` method
- `len()` function
- Accumulator variable
- Arithmetic operations

### Logic
1. Import the array module.
2. Take the number of elements (`n`) as input.
3. Initialize an empty integer array.
4. Initialize `total = 0` to store the sum.
5. Use a for loop to take `n` integer inputs.
6. Append each input to the array.
7. Add each entered number to `total`.
8. Use `len()` to calculate the number of elements.
9. Calculate the average by dividing the total by the number of elements.
10. Display the sum and average.

### Code
```python
from array import array

n = int(input("Enter n: "))
ar = array('i', [])
total = 0

for i in range(1, n + 1):
    an = int(input("Enter any number: "))
    ar.append(an)
    total = total + an

l = len(ar)

print("Array:", ar)
print("Sum =", total)

if l > 0:
    print("Average =", total / l)
else:
    print("Average cannot be calculated for an empty array.")
```

### Example Output
```text
Enter n: 4
Enter any number: 10
Enter any number: 20
Enter any number: 30
Enter any number: 40

Array: array('i', [10, 20, 30, 40])
Sum = 100
Average = 25.0
```

### Key Learning
- An accumulator variable can calculate the sum while collecting input.
- `append()` adds elements to an array.
- `len()` returns the total number of elements.
- Average is calculated by dividing the sum by the number of elements.
- Empty arrays must be handled to avoid division by zero.

### Progress
**Day 80/100 – Completed**
