# Assignment No. 4
# Question No. 23
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to calculate the average of a list
def average(values):
    if not values:
        return None
    return sum(values) / len(values)

numbers = [10, 20, 30, 40, 50]
print("Average =", average(numbers))
