# Q16: Write a function to find the greatest among three numbers
def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c

print("Greatest among (12, 45, 29):", greatest_of_three(12, 45, 29))
