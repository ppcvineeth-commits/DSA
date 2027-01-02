"""
You are given two integers n1 and n2. You need find the Lowest Common Multiple (LCM) of the two given numbers. Return the LCM of the two numbers.
"""

n1 = int(input("Enter: "))
n2 = int(input("Enter: "))
mx = max(n1, n2)
while True:
    if mx % n1 == 0 and mx % n2 == 0:
        break
    mx += 1
print(mx)
