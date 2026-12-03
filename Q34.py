# Assignment No. 4
# Question No. 34
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Count uppercase and lowercase characters in a string
def count_case(text):
    uppercase = 0
    lowercase = 0

    for character in text:
        if character.isupper():
            uppercase += 1
        elif character.islower():
            lowercase += 1

    return uppercase, lowercase

value = input("Enter a string: ")
upper_count, lower_count = count_case(value)

print("Uppercase characters =", upper_count)
print("Lowercase characters =", lower_count)
