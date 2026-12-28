"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

    A
   ABA
  ABCBA
 ABCDCBA
ABCDEDCBA
Print the pattern in the function given to you.
"""

n = int(input("Enter: "))
for i in range(1, n+1):
    print(" "*(n - i), end = "")
    for j in range(i):
        print(chr(ord("A") + j), end = "")
    for j in range(i - 2, -1, -1):
        print(chr(ord("A") + j), end="")
    print()    
        

    