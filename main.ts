//  1. Ask for the pizza size right when the game starts
let diameter = game.askForNumber("Enter pizza size:")
//  2. Calculate the costs
let subtotal = 1.75 + 0.5 * diameter
let tax = subtotal * 0.13
let total = subtotal + tax
//  3. Show the final total on the screen
game.splash("Total Cost:", "" + ("" + total))
