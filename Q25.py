# Assignment No. 4
# Question No. 25
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Find string length without using len()
def string_length(text):
    count = 0
    for character in text:
        count += 1
    return count

value = input("Enter a string: ")
print("Length of string =", string_length(value))
