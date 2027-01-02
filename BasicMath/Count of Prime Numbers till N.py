"""
You are given an integer n. You need to find out the number of prime numbers in the range [1, n] (inclusive). Return the number of prime numbers in the range.
"""

def check_prime(n):
    if n == 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i*i <= n:
        if n % i == 0:
            return False
        i += 2
    return True
n = int(input("Enter: "))
r = 0
for i in range(1, n):
    a = check_prime(i)
    if a == True:
        r += 1
print(r)