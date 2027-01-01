"""
You are given an integer n. You need to check whether it is an armstrong number or not. Return true if it is an armstrong number, otherwise return false.

An armstrong number is a number which is equal to the sum of the digits of the number, raised to the power of the number of digits.
"""

n = input("Enter: ")
r = len(n)
a = 0
for i in n:
    a += int(i)**r
if a == int(n):
    print(True)
else:
    print(False)