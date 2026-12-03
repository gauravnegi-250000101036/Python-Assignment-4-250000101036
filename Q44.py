# Assignment No. 4
# Question No. 44
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Demonstrate importing a specific function from a module
from math import sqrt

number = float(input("Enter a non-negative number: "))
if number >= 0:
    print("Square root =", sqrt(number))
else:
    print("Enter a non-negative number.")
