# Question number 67:
# Write a program to print Pascal's triangle for n rows.
n = int(input("Enter number of rows: "))
row = [1]
for i in range(n):
    print(" " * (n-i), end="")
    for num in row:
        print(num, end=" ")
    print()
    new_row = [1]
    for a in range(len(row)-1):
        total = row[a] + row[a+1]
        new_row.append(total)
    new_row.append(1)
    row = new_row
# I'll be honest i didnt know how to dao this at all so i used ai for my help.