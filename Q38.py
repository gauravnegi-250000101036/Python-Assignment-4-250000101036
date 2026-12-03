# Assignment No. 4
# Question No. 38
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Difference between local and global variables with the same name
value = "Global variable"

def display_value():
    value = "Local variable"
    print("Inside function:", value)

display_value()
print("Outside function:", value)
