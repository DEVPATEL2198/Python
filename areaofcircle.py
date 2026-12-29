
radius = input("Enter the radius of the circle: ")
diameter = input("Enter the diameter of the circle: ")

radius = float(radius)
diameter = float(diameter)

area = 3.14 * radius ** 2
print(f"The area of the circle is {area}")



"""
How it works
input() asks a question and returns your answer as text.
float() turns that text into a decimal number.
radius ** 2 means radius squared.
3.14 is an approximate value of pi.
print(f"...") shows the result, filling in the value of {area}.
Example

For radius 5:

The area of the circle is 78.5
"""