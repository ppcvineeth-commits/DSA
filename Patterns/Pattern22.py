"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

5 5 5 5 5 5 5 5 5 
5 4 4 4 4 4 4 4 5 
5 4 3 3 3 3 3 4 5 
5 4 3 2 2 2 3 4 5 
5 4 3 2 1 2 3 4 5 
5 4 3 2 2 2 3 4 5 
5 4 3 3 3 3 3 4 5 
5 4 4 4 4 4 4 4 5 
5 5 5 5 5 5 5 5 5
Print the pattern in the function given to you.
"""

n = int(input("Enter: "))

size = 2 * n - 1
for i in range(size):
    row = []
    for j in range(size):
        layer = min(i, j, size - 1 - i, size - 1 - j)
        row.append(str(n - layer))
    print(" ".join(row))
