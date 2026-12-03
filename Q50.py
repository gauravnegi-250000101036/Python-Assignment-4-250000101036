# Assignment No. 4
# Question No. 50
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Import functions from two modules in a user-defined package
# Package student_package contains student_info.py and marks.py.
from student_package.student_info import display_student
from student_package.marks import calculate_total

display_student("Aman", 101, "B.Tech CSE")
marks = [80, 85, 90, 88, 92]
print("Marks:", marks)
print("Total marks =", calculate_total(marks))
