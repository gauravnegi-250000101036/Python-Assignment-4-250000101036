# Assignment No. 4
# Question No. 7
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Calculate factorial using the math module
import math

number = int(input("Enter a non-negative integer: "))

if number >= 0:
    print("Factorial =", math.factorial(number))
else:
    print("Factorial is not defined for negative integers.")
