# Assignment No. 4
# Question No. 13
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to calculate the area of a circle
import math

def circle_area(radius):
    return math.pi * radius * radius

radius = float(input("Enter radius: "))
if radius >= 0:
    print("Area of circle =", round(circle_area(radius), 2))
else:
    print("Radius cannot be negative.")
