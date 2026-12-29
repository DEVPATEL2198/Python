#variable = a container for storing data values(string, integer, float, boolean, etc.)
# a variable is created the moment you first assign a value to it.
 
#  Important points about variables in Python:  # 
# F string = we use f-string to format strings in python. It is a way to embed expressions inside string literals, using curly braces {}. The expressions are evaluated at runtime and then formatted using the specified format string.


# string 


first_name = "John"
last_name = "Doe"
print(first_name + " " + last_name)

print(f"My name is {first_name} {last_name}")


#Integer


age = 30
quantity = 30
print(f"im buying {quantity} ice-creams")
print(f"My age is {age}")



#float



price = 19.99
gpa=3.5
print(f"The price of this  burger  is ${price}")
print(f"My GPA is {gpa} in 9 sem ")


#boolean


is_student = False
if is_student:
    print("I am a student")
else:
    print("I am not a student")