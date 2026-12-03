# Assignment No. 4
# Question No. 8
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Calculate GCD and LCM of two numbers
import math

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

gcd_value = math.gcd(a, b)
if a == 0 or b == 0:
    lcm_value = 0
else:
    lcm_value = abs(a * b) // gcd_value

print("GCD =", gcd_value)
print("LCM =", lcm_value)
