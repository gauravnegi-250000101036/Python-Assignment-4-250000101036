# Assignment No. 4
# Question No. 20
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to reverse a given string
def reverse_string(text):
    reversed_text = ""
    for character in text:
        reversed_text = character + reversed_text
    return reversed_text

value = input("Enter a string: ")
print("Reversed string =", reverse_string(value))
