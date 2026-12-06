# Question number 73:
# Write a program to count the frequency of each character in a string.
str=input("Enter any string:")
dic={}
for char in str:
    if char in dic:
        dic[char]+=1
    else:
        dic[char]=1
print(dic)