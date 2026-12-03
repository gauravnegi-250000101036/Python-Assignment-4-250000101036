# Assignment No. 4
# Question No. 22
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to find the largest element in a list
def largest_element(values):
    if not values:
        return None
    return max(values)

numbers = [12, 45, 7, 89, 34]
print("Largest element =", largest_element(numbers))
