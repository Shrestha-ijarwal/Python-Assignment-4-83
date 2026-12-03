# Q28: Write a function to calculate simple interest using arguments and a return statement
def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

si = simple_interest(15000, 6, 3)
print("Simple Interest:", si)
