# Assignment No. 4
# Question No. 6
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Calculate square root using the math module
import math

number = float(input("Enter a non-negative number: "))

if number >= 0:
    print("Square root =", math.sqrt(number))
else:
    print("Square root of a negative number is not a real number.")
