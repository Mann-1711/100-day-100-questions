# Question number 69:
# Write a program to count the number of vowels and consonants in a string.
str=input("Enter any string value:").lower()
vowels=0
consonants=0
for i in str:
    
    if i in "aeiou":
        vowels+=1
    elif i.isalpha():
        consonants+=1
print("No of vowels in string=",vowels)
print("NO of consonants in string=",consonants)