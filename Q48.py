# Assignment No. 4
# Question No. 48
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Calculate a mathematical expression using the math module
import math

x = float(input("Enter a non-negative value of x: "))

if x >= 0:
    result = math.sqrt(x) + math.pow(x, 2) + math.log(x + 1)
    print("Result =", result)
else:
    print("Please enter a non-negative value.")
