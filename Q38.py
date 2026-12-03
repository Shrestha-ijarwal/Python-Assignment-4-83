# Q38: Demonstrate the difference between local and global variables having the same name
x = 100  # Global variable

def test_scope():
    x = 50  # Local variable
    print("Inside function (local x):", x)

test_scope()
print("Outside function (global x):", x)
