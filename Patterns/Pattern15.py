"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

ABCDE

ABCD

ABC

AB

A

Print the pattern in the function given to you.
"""

n = int(input("enter: "))
for i in range(n, 0 , -1):
    for j in range(i):
        print(chr(ord("A") + j), end = "")
    print()