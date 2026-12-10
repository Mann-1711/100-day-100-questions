## Day 76: Check Whether Two Strings Are Anagrams

### Problem Statement
Write a Python program to check whether two strings are anagrams of each other.

### File
`day76_anagram_check.py`

### Concepts Used
- Strings
- User input
- Conditional statements (`if` and `else`)
- Built-in functions (`len()` and `sorted()`)
- String comparison (`==`)

### Logic
1. Take two strings as input.
2. Check whether both strings have the same length.
3. If lengths are different, they cannot be anagrams.
4. Sort both strings using `sorted()`.
5. Compare the sorted lists.
6. If both lists are equal, they are anagrams; otherwise, they are not.

### Code
```python
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if len(s1) == len(s2):
    if sorted(s1) == sorted(s2):
        print("Anagrams")
    else:
        print("Not Anagrams")
else:
    print("Not Anagrams")
```

### Example Output
```text
Enter first string: listen
Enter second string: silent
Anagrams
```

### Key Learning
- Learned how to identify anagrams.
- Practised using `len()` and `sorted()`.
- Understood character sorting and comparison.
- Improved string manipulation skills.

**Day 76/100 – 100 Days of Code**
