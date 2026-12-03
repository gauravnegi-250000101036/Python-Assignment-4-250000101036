# Assignment No. 4
# Question No. 17
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to calculate factorial
def factorial(number):
    if number < 0:
        return None

    result = 1
    for i in range(1, number + 1):
        result *= i
    return result

value = int(input("Enter a non-negative integer: "))
answer = factorial(value)

if answer is None:
    print("Factorial is not defined for negative numbers.")
else:
    print("Factorial =", answer)
