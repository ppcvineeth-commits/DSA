"""
You are given an integer n. Return the largest digit present in the number.

"""
n = input("Enter: ")
maximum = 0
for i in n:
    if int(i) > maximum:
        maximum = int(i)
print(maximum)