

length = input("Enter the length of the rectangle: ")
width = input("Enter the width of the rectangle: ")

length = float(length)
width = float(width)

area = length * width
print(f"The area of the rectangle is {area}")


"""
How it works
input() asks a question and returns your answer as text.
float() turns that text into a decimal number.
length * width calculates the area.
print(f"...") shows the result, filling in the value of {area}.
Example

For length 5 and width 3:

The area of the rectangle is 15.0

"""