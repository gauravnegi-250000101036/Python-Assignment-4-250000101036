# Assignment No. 4
# Question No. 14
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to find square and cube of a number
def square_and_cube(number):
    return number ** 2, number ** 3

value = float(input("Enter a number: "))
square, cube = square_and_cube(value)

print("Square =", square)
print("Cube =", cube)
