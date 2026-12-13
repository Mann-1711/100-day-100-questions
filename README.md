## Day 78 – Toggle Case of Each Character in a String

### Problem Statement
Write a Python program to toggle the case of every alphabetic character in a string. Convert uppercase letters to lowercase and lowercase letters to uppercase without using built-in case conversion methods.

### File
`day78_toggle_case.py`

### Concepts Used
- Strings
- For loop
- If-elif-else conditions
- ASCII values
- `ord()` and `chr()`
- String concatenation
- Character comparison

### Logic
1. Take a string as input.
2. Create an empty string to store the result.
3. Traverse the original string using a for loop.
4. Use `ord()` to obtain the ASCII value of each character.
5. If the value is between 65 and 90, add 32 to convert uppercase to lowercase.
6. If the value is between 97 and 122, subtract 32 to convert lowercase to uppercase.
7. Otherwise, keep the character unchanged.
8. Append each converted character to the result string.
9. Print the final string.

### Code
```python
s = input("Enter any string: ")
str2 = ""

for char in s:
    i = ord(char)

    if i >= 65 and i <= 90:
        i = i + 32
        a = chr(i)
        str2 = str2 + a

    elif i >= 97 and i <= 122:
        i = i - 32
        b = chr(i)
        str2 = str2 + b

    else:
        str2 = str2 + char

print(str2)
```

### Example Output
```text
Enter any string: HelLo World 123!
hELlO wORLD 123!
```

### Key Learning
- ASCII values of uppercase English letters range from 65 to 90.
- ASCII values of lowercase English letters range from 97 to 122.
- The difference between corresponding uppercase and lowercase ASCII values is 32.
- `ord()` converts a character into its numerical code, while `chr()` converts a numerical code into a character.
- Numbers, spaces and special characters remain unchanged.

### Progress
**Day 78/100 – Completed**
