# Assignment No. 4
# Question No. 35
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function that returns sum and product of two numbers
def sum_and_product(a, b):
    return a + b, a * b

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

total, product = sum_and_product(x, y)
print("Sum =", total)
print("Product =", product)
