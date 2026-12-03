# Assignment No. 4
# Question No. 32
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Demonstrate variable-length arguments using *args
def calculate_sum(*numbers):
    return sum(numbers)

print("Sum of two values =", calculate_sum(10, 20))
print("Sum of five values =", calculate_sum(10, 20, 30, 40, 50))
