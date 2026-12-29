item = input("what item u like to buy")
price = float(input("what is the price of the item"))
quantity = int(input("how many items u want to buy"))
total = price * quantity

print(f"The total cost for {quantity} x {item}(s)")
print(f"Your total is : ${total  }")

