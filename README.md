## Day 76: Find the First Non-Repeating Character in a String

### Problem Statement
Write a Python program to find the first non-repeating character in a given string using a dictionary.

### File
`day76_first_non_repeating_character.py`

### Concepts Used
- Strings
- For loops
- Dictionaries
- Conditional statements (`if-else`)
- Dictionary key-value pairs
- Frequency counting
- `break` statement

### Logic
1. Take a string as input from the user.
2. Initialize an empty dictionary to store character frequencies.
3. Iterate through each character in the string.
4. Check whether the character already exists in the dictionary:
   - If yes, increase its frequency by 1.
   - If no, add it with an initial frequency of 1.
5. Iterate through the original string again to preserve character order.
6. Check whether the frequency of the current character is equal to 1.
7. If found, print the character and use `break` to stop the loop.
8. If no such character exists, display an appropriate message.

### Code
```python
s = input("Enter any string: ")
bc = {}

for char in s:
    if char in bc:
        bc[char] += 1
    else:
        bc[char] = 1

found = False

for char in s:
    if bc[char] == 1:
        print("First non-repeating character:", char)
        found = True
        break

if not found:
    print("No non-repeating character found.")
```

### Example Output 1
```text
Enter any string: swiss
First non-repeating character: w
```

### Example Output 2
```text
Enter any string: aabb
No non-repeating character found.
```

### Key Learning
- Learned how to combine dictionaries and loops to solve string problems.
- Practised character frequency counting.
- Understood how to find the first character based on its frequency.
- Learned why iterating through the original string preserves character order.
- Practised using the `break` statement to stop a loop once the required result is found.
- Understood how to handle cases where no non-repeating character exists.

**Day 76/100 – 100 Days of Code**
