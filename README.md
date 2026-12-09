## Day 75: Remove All Spaces from a String

### Problem Statement
Write a Python program to remove all spaces from a given string without using built-in string replacement functions.

### File
`day75_remove_spaces.py`

### Concepts Used
- Strings
- For loops
- Conditional statements (`if`)
- String concatenation
- String comparison (`!=`)
- User input

### Logic
1. Take a string as input from the user.
2. Initialize an empty string to store the result.
3. Iterate through each character of the original string.
4. Check whether the current character is not equal to a space.
5. If it is not a space, add it to the new string.
6. Skip all space characters.
7. Print the final string without spaces.

### Code
```python
s = input("Enter any string: ")
new = ""

for char in s:
    if char != " ":
        new = new + char

print(new)
```

### Example Output
```text
Enter any string: I love Python programming
IlovePythonprogramming
```

### Key Learning
- Learned how to remove spaces using a for loop and conditional statements.
- Practised checking characters using the inequality operator (`!=`).
- Improved understanding of string traversal and concatenation.
- Learned how to construct a new string by selectively adding characters.

**Day 75/100 – 100 Days of Code**
