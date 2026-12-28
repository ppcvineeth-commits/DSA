"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

**********
****  ****
***    ***
**      **
*        *
*        *
**      **
***    ***
****  ****
**********
Print the pattern in the function given to you.
"""

n = int(input("Enter: "))
for i in range(n):
    print("*"*(n - i) + " "*(2*i), end = "")
    print("*"*(n - i))
for i in range(1 , n + 1):
    print("*"*i + " "*(2*(n - i)), end = "")
    print("*"*i)