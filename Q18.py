# Assignment No. 4
# Question No. 18
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to check whether a number is prime
def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True

value = int(input("Enter an integer: "))
if is_prime(value):
    print("Prime number")
else:
    print("Not a prime number")
