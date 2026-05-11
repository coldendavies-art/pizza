# 1. Ask for the pizza size right when the game starts
diameter = game.ask_for_number("Enter pizza size:")
# 2. Calculate the costs
subtotal = 1.75 + 0.5 * diameter
tax = subtotal * 0.13
total = subtotal + tax
# 3. Show the final total on the screen
game.splash("Total Cost:", "" + str(total))