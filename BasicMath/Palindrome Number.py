"""
You are given an integer n. You need to check whether the number is a palindrome number or not. Return true if it's a palindrome number, otherwise return false.
"""
n = input("Enter: ")
if n == n[::-1]:
    print(True)
else:
    print(False)