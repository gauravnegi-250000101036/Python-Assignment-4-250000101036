# Assignment No. 4
# Question No. 39
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Modify a global variable using the global keyword
count = 10

def update_count():
    global count
    count = count + 5

print("Before function call:", count)
update_count()
print("After function call:", count)
