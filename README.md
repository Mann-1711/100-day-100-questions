## Day 68 – Find the Length of a String Without Using an Inbuilt Function

### Problem Statement
Write a program to find the length of a string without using an inbuilt function like `len()`.

### File
`day68_string_length.py`

### Concepts Used
- Strings
- `for` loops
- Variables
- Iteration
- Counter variable

### Logic
1. Take a string as input from the user.
2. Initialize a counter variable `count = 0`.
3. Use a `for` loop to iterate through each character of the string.
4. Increase the counter by 1 for every character.
5. Print the final value of the counter.

### Code
```python
s = input("Enter any string value: ")
count = 0

for items in s:
    count += 1

print(count)
```

### Example Output
```text
Enter any string value: Hello
5
```

### Key Learning
Learned how to iterate through a string character by character using a `for` loop. Understood how a counter variable can calculate the length of a string without using the built-in `len()` function.

**Day 68/100 – Completed**
