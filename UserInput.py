# Input() = A function that allows the user to input data from the console. It reads a line from input, converts it into a string (stripping a trailing newline), and returns that.

#  Important points about variables in Python:  # 
# F string = we use f-string to format strings in python. It is a way to embed expressions inside string literals, using curly braces {}. The expressions are evaluated at runtime and then formatted using the specified format string.


name = input("what is your name  ?")
age = input("what is your age ?")

age = int(age)
age = age + 1
print( f"Hello, {name}!")
print(f"Your age is {age}!")

