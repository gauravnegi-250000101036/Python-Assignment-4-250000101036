# Assignment No. 4
# Question No. 16
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to find the greatest among three numbers
def greatest(a, b, c):
    return max(a, b, c)

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))

print("Greatest number =", greatest(x, y, z))
