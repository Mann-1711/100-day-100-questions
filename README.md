# Day 66 – Number Triangle Pattern

### Problem Statement
Write a Python program to print a number triangle where each row `i` contains numbers from 1 to `i`.

### File
`Day_66.py`

### Concepts Used
- Nested For Loops
- `range()` Function
- Loop Counters
- Number Patterns
- `print()` and `end` parameter

### Logic
1. Take the height of the triangle as input from the user.
2. Use an outer `for` loop to control the rows, starting from 1 and ending at `n`.
3. Use an inner `for` loop to print numbers from 1 to the current row number `i`.
4. Use `print(a, end="")` to print numbers on the same line.
5. Use `print()` after the inner loop to move to the next row.

### Code

```python
n = int(input("Enter any number:"))

for i in range(1, n + 1):
    for a in range(1, i + 1):
        print(a, end="")
    print()
```

### Example Output

**Input:**
```text
Enter any number: 5
```

**Output:**
```text
1
12
123
1234
12345
```

### Key Learning
- Practised nested `for` loops.
- Understood how the outer loop controls rows.
- Learned how the inner loop controls the numbers printed in each row.
- Improved understanding of Python's `range()` function.
- Practised using `end=""` to print multiple values on the same line.

**Day 66/100 – Consistency over shortcuts.**
