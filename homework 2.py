import math

response=input("Enter a number to find the area of a circle: ")
radius = float(response)
area = math.pi * radius ** 2
print("The area of the circle with radius", radius, "is", area)