## Day 72: Convert String to Uppercase and Lowercase Without Built-in Functions

### Problem Statement
Write a Python program to convert a given string into uppercase and lowercase without using built-in case conversion functions such as `upper()` and `lower()`.

### File
`day72_case_conversion.py`

### Concepts Used
- Strings
- For loops
- ASCII values
- `ord()` function
- `chr()` function
- Conditional statements (`if-else`)
- String concatenation (`+=`)

### Logic
1. Take a string as input from the user.
2. Initialize two empty strings: `low` and `upp`.
3. Iterate through each character using a loop.
4. Use `ord()` to obtain the ASCII value of each character.
5. For uppercase letters (65–90), add 32 to convert them into lowercase.
6. For lowercase letters (97–122), subtract 32 to convert them into uppercase.
7. Preserve spaces, numbers and special characters without modification.
8. Display both converted strings.

### Code
```python
s = input("Enter any string value: ")
low = ""
upp = ""

for char in s:
    i = ord(char)

    if 65 <= i <= 90:
        low += chr(i + 32)
        upp += char

    elif 97 <= i <= 122:
        upp += chr(i - 32)
        low += char

    else:
        low += char
        upp += char

print("Uppercase:", upp)
print("Lowercase:", low)
```

### Example Output
```text
Enter any string value: Hello World 123

Uppercase: HELLO WORLD 123
Lowercase: hello world 123
```

### Key Learning
- Understood how ASCII values represent uppercase and lowercase English letters.
- Learned to use `ord()` and `chr()` for character conversion.
- Practised string concatenation and conditional logic.
- Learned how to preserve numbers, spaces and special characters during string manipulation.
- Implemented case conversion without using built-in case functions.

**Day 72/100 – 100 Days of Code**
