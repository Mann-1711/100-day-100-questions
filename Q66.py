# Question number 66:
# Write a program to print a number triangle (row i contains numbers 1 to i).
n=int(input("Enter any number:"))
for i in range(1,n+1):
    for a in range(1,i+1):
        print(a,end="")
    print()