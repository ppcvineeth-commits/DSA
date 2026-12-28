"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

*****
*   *
*   *
*   *
*****
Print the pattern in the function given to you.
"""
n = int(input("Enter: "))
print("*"*n)
for j in range(n - 2):        
    print("*" + " "*(n - 2) + "*")
print("*"*n)