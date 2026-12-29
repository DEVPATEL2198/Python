item = input("what item u like to buy")
price = float(input("what is the price of the item"))
quantity = int(input("how many items u want to buy"))
total = price * quantity

print(f"The total cost for {quantity} x {item}(s)")
print(f"Your total is : ${total  }")


"""
How it works
input() asks a question and returns your answer as text.
float() turns the price into a decimal number.
int() turns the quantity into a whole number.
price * quantity calculates the total.
print(f"...") shows the result, filling in the values inside { }.
Example

For apple, price 20, quantity 3:

The total cost for 3 x apple(s)
Your total is : $60.0 """

