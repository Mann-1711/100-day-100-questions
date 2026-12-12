## Day 77 – Replace a Character in a String

### Problem Statement
Write a Python program to replace all occurrences of a specific character in a string with another character without using the built-in `replace()` method.

### File
`day77_replace_character_in_string.py`

### Concepts Used
- Strings
- For loop
- If-else conditions
- String concatenation
- Character comparison
- Variables

### Logic
1. Take a string as input.
2. Ask the user for the character to be replaced and the replacement character.
3. Create an empty string called `bc` to store the result.
4. Traverse the original string using a for loop.
5. If the current character matches the character to be replaced, append the replacement character to `bc`.
6. Otherwise, append the original character.
7. Print the final string.

### Code
```python
s = input("Enter any string: ")
c1 = input("Enter any character to replace: ")
c2 = input("Enter replacement character: ")

bc = ""

for char in s:
    if char == c1:
        bc = bc + c2
    else:
        bc = bc + char

print(bc)
```

### Example Output
```text
Enter any string: banana
Enter any character to replace: a
Enter replacement character: o
bonono
```

### Key Learning
- Python strings are immutable, so individual characters cannot be changed directly.
- A new string can be constructed by traversing the original string.
- Variable reassignment inside a loop can unintentionally change the condition for later iterations.

### Progress
**Day 77/100 – Completed**
