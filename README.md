## Day 74: Check Whether a String Is a Palindrome

### Problem Statement
Write a Python program to check whether a given string is a palindrome or not.

A palindrome is a string that reads the same forward and backward.

### File
`day74_string_palindrome.py`

### Concepts Used
- Strings
- For loops
- String concatenation
- String reversal using iteration
- Conditional statements (`if-else`)
- String comparison

### Logic
1. Take a string as input from the user.
2. Initialize an empty string to store the reversed string.
3. Iterate through each character of the original string.
4. Add each character to the beginning of the reversed string.
5. Compare the original string with the reversed string.
6. If both strings are equal, print that the string is a palindrome.
7. Otherwise, print that the string is not a palindrome.

### Code
```python
s = input("Enter any string: ")
bc = ""

for char in s:
    bc = char + bc

if s == bc:
    print("This string is a palindrome.")
else:
    print("This string is not a palindrome.")
```

### Example Output 1
```text
Enter any string: madam
This string is a palindrome.
```

### Example Output 2
```text
Enter any string: hello
This string is not a palindrome.
```

### Key Learning
- Learned how to reverse a string using a for loop.
- Understood how adding characters at the beginning reverses a string.
- Practised comparing two strings using the equality operator (`==`).
- Improved understanding of string manipulation and conditional statements.

**Day 74/100 – 100 Days of Code**
