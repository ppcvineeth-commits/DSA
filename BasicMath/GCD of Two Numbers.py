"""
You are given two integers n1 and n2. You need find the Greatest Common Divisor (GCD) of the two given numbers. Return the GCD of the two numbers.
"""

n1 = int(input("Enter: "))
n2 = int(input("Enter: "))
if n1 > n2:
    mn = n2
else:
    mn = n1

for i in range(1, mn + 1):
    if n1 % i == 0 and n2 % i == 0:
        gcd = i
print(gcd)