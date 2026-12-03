# Assignment No. 4
# Question No. 19
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to check whether a string is a palindrome
def is_palindrome(text):
    cleaned_text = text.replace(" ", "").casefold()
    return cleaned_text == cleaned_text[::-1]

value = input("Enter a string: ")
if is_palindrome(value):
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
