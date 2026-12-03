# Assignment No. 4
# Question No. 49
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Use a user-defined module for student marks calculation
# The module file marks_module.py is included in this folder.
from marks_module import calculate_result

marks = []
for i in range(1, 6):
    value = float(input(f"Enter marks for subject {i}: "))
    marks.append(value)

total, average, percentage = calculate_result(marks)

print("Total marks =", total)
print("Average marks =", average)
print("Percentage =", percentage, "%")
