# Assignment No. 4
# Question No. 24
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to count vowels in a string
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0

    for character in text:
        if character in vowels:
            count += 1
    return count

value = input("Enter a string: ")
print("Number of vowels =", count_vowels(value))
