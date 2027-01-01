"""
You are given an integer n. You need to return the number of odd digits present in the number.

The number will have no leading zeroes, except when the number is 0 itself.
"""
n = input("Enter: ")
c = 0
for i in n:
    if int(i) % 2 != 0:
        c += 1
print("Number of odd numbers: ", c)