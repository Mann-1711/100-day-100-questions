## Question 69: Count Vowels and Consonants in a String

### Problem Statement
Write a program to count the number of vowels and consonants in a given string.

### File
`day69_vowels_consonants.py`

### Concepts Used
- String manipulation
- `for` loop
- `if-elif` conditional statements
- `in` operator
- `isalpha()` method
- `lower()` method
- Counter variables

### Logic
1. Take a string as input and convert it to lowercase.
2. Initialize two counters: `vowels` and `consonants`.
3. Iterate through each character using a `for` loop.
4. Check whether the character belongs to `"aeiou"`.
5. If true, increment the vowel counter.
6. Otherwise, check whether the character is an alphabet using `isalpha()`.
7. If true, increment the consonant counter.
8. Print both counts.

### Code
```python
s = input("Enter any string value: ").lower()

vowels = 0
consonants = 0

for i in s:
    if i in "aeiou":
        vowels += 1
    elif i.isalpha():
        consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
```

### Example Output
```text
Enter any string value: Python 123 Programming!

Vowels: 4
Consonants: 14
```

### Key Learning
- Learned how to differentiate vowels and consonants.
- Understood how to use `isalpha()` to identify alphabetic characters.
- Practised string iteration and conditional counting.
- Learned to ignore spaces, numbers and special characters.

**Day 69/100** 🚀
