# Assignment No. 4
# Question No. 33
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function that accepts a list and returns its largest element
def find_largest(numbers):
    if not numbers:
        return None
    return max(numbers)

values = [12, 67, 34, 89, 23]
print("Largest element =", find_largest(values))
