# Assignment No. 4
# Question No. 15
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to check whether a number is even or odd
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"

value = int(input("Enter an integer: "))
print("The number is", check_even_odd(value))
