diameter = float(input("Enter pizza size: "))
subtotal = 1.75 + 0.5 * diameter
tax = subtotal * 0.13
total = subtotal + tax

print("Total Cost:", round(total, 2))
