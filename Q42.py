# Assignment No. 4
# Question No. 42
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Import arithmetic functions from a user-defined module
# The module file arithmetic_module.py is included in this folder.
import arithmetic_module

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition =", arithmetic_module.add(a, b))
print("Subtraction =", arithmetic_module.subtract(a, b))
print("Multiplication =", arithmetic_module.multiply(a, b))

if b != 0:
    print("Division =", arithmetic_module.divide(a, b))
else:
    print("Division by zero is not allowed.")
