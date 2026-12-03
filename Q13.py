# Q13: Write a function to calculate the area of a circle
import math

def circle_area(radius):
    return math.pi * radius ** 2

r = float(input("Enter radius: "))
print(f"Area of circle: {circle_area(r):.2f}")
