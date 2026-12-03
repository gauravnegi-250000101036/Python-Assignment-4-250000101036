# Assignment No. 4
# Question No. 28
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Function to calculate simple interest using arguments and return
def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

p = float(input("Enter principal amount: "))
r = float(input("Enter rate of interest: "))
t = float(input("Enter time in years: "))

print("Simple Interest =", simple_interest(p, r, t))
