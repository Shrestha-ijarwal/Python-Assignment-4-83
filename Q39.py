# Q39: Modify a global variable inside a function using the global keyword
counter = 10

def increment():
    global counter
    counter += 5
    print("Inside function, counter =", counter)

print("Before function call, counter =", counter)
increment()
print("After function call, counter =", counter)
