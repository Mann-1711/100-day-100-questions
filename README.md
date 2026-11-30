## Day 67 – Pascal's Triangle

### Problem Statement
Write a program to print Pascal's Triangle for `n` rows.

### File
`day67_pascal_triangle.py`

### Concepts Used
- Nested `for` loops
- Lists
- List indexing
- `len()` function
- `append()` method
- Variables and arithmetic operations
- String multiplication for spacing

### Logic
1. Take the number of rows as input.
2. Initialize the first row as `[1]`.
3. Use an outer loop to control the number of rows.
4. Print spaces to align the triangle.
5. Use an inner loop to print the current row.
6. Create a new row starting with `1`.
7. Add adjacent elements of the previous row to calculate the middle numbers.
8. Append another `1` at the end of the new row.
9. Update the current row using the newly generated row.
10. Repeat until all rows are printed.

### Code
```python
n = int(input("Enter number of rows: "))

row = [1]

for i in range(n):
    print(" " * (n-i), end="")

    for num in row:
        print(num, end=" ")

    print()

    new_row = [1]

    for a in range(len(row)-1):
        total = row[a] + row[a+1]
        new_row.append(total)

    new_row.append(1)
    row = new_row
```

### Example Output
For `n = 5`:

```text
     1
    1 1
   1 2 1
  1 3 3 1
 1 4 6 4 1
```

### Key Learning
Learned how to generate Pascal's Triangle dynamically using nested loops and lists. Understood how list indexing helps access adjacent elements and how the `append()` method builds each new row using the previous row.

**Day 67/100 – Completed**
