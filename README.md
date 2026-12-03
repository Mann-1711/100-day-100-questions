## Question 70: Count the Number of Words in a Sentence

### Problem Statement
Write a program to count the total number of words in a given sentence.

### File
`day70_count_words.py`

### Concepts Used
- String manipulation
- `split()` method
- `len()` function
- Variables
- User input

### Logic
1. Take a sentence as input from the user.
2. Use the `split()` method to separate the sentence into individual words.
3. Store the resulting words in a list.
4. Use the `len()` function to count the number of elements in the list.
5. Display the total number of words.

### Code
```python
sen = input("Enter any sentence: ")

words = sen.split()
count = len(words)

print("Number of words:", count)
```

### Example Output
```text
Enter any sentence: I love Python programming
Number of words: 4
```

### Key Learning
- Learned how to count words in a sentence.
- Understood how the `split()` method separates words using whitespace.
- Practised using `len()` to count list elements.
- Learned that `split()` handles multiple spaces between words automatically.

**Day 70/100** 🚀
