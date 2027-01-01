"""
You are given an integer n. Return the value of n! or n factorial.
Factorial of a number is the product of all positive integers less than or equal to that number.
"""

n = int(input("Enter: "))
res = 1
for i in range(1, n+1):
    res *= i
print(res)

