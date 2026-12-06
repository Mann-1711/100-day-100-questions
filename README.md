## Day 73: Count Frequency of Each Character in a String

### Problem Statement
Write a Python program to count the frequency of each character in a given string using a dictionary.

### File
`day73_character_frequency.py`

### Concepts Used
- Strings
- For loops
- Dictionaries
- Conditional statements (`if-else`)
- Dictionary keys and values
- Dictionary membership (`in`)
- Frequency counting

### Logic
1. Take a string as input from the user.
2. Initialize an empty dictionary to store characters and their frequencies.
3. Iterate through each character in the string.
4. Check whether the character already exists in the dictionary:
   - If yes, increase its frequency by 1.
   - If no, add the character to the dictionary with an initial frequency of 1.
5. Display the dictionary containing each character and its frequency.

### Code
```python
s = input("Enter any string: ")
dic = {}

for char in s:
    if char in dic:
        dic[char] += 1
    else:
        dic[char] = 1

print(dic)
```

### Example Output
```text
Enter any string: hello
{'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

### Key Learning
- Learned how to use dictionaries for frequency counting.
- Understood dictionary key-value pairs.
- Practised checking whether a key exists using the `in` operator.
- Learned to update dictionary values dynamically.
- Improved understanding of string traversal and character counting.

**Day 73/100 – 100 Days of Code**
