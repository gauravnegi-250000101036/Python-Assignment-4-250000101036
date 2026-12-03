# Assignment No. 4
# Question No. 21
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to calculate the sum of digits
def digit_sum(number):
    number = abs(number)
    total = 0

    while number > 0:
        total += number % 10
        number //= 10
    return total

value = int(input("Enter an integer: "))
print("Sum of digits =", digit_sum(value))
