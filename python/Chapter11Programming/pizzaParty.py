## Section 11 - Pizza Party Planner
# Party for 23 people. Each Person eats 3 slices. Each pizza has 8 slices.
# Each pizza costs $12.99. 8% sales tax. Jordan has $140 cash.

# 7-Step Process
# Step 1 - Understand The Problem: 
#   inputs = guests, slices/person, cash paid, organizer name, price/pizza, 
#   outputs = 
# Step 2 - Work An Example By Hand: 
# Step 3 - Psuedocode
#       from math import ceil
#       Slices per pizza = 8
#       Slices per person = 3
#       Number of people = 23
#       Number of slices needed = number of people * slices per person
#       Number of pizzas = ceil(number of slices needed / slices per pizza)
#       Leftover slices = (number of pizzas * slices per pizza) - number of slices needed
#       Subtotal = number of pizzas * pizza price
#       Total = subtotal * (1 + tax)
#       Change = cash paid - total
#       print(Change)
#       Change in pennies = change * 100
#       dollarsLeft = change in pennies // 100
#       print(dollarsLeft)
#       change = change - (dollarsLeft * 100)
#       quartersLeft = change // 25
#       print(quartersLeft)
#       change = change - (quartersLeft * 25)
#       dimesLeft = change // 10
#       print(dimesLeft)
#       change = change - (dimesLeft * 10)
#       nickelsLeft = change // 5
#       print(nickelsLeft)
#       change = change - (nickelsLeft * 5)
#       penniesLeft = change
#       print(penniesLeft)
#       
# Step 4 - Variables & Constants: All Integers (use // and %)
# Step 5 - Turn Psuedocode into Python
# Step 6 - Add Input and Output
# Step 7 - Put it Together and Test with the Hand Example
# First Test Case: 
# Second Test Case: 
# Third Test Case: 

# Constants
SLICES_PIZZA = 8
TAX_RATE = 0.08
PENNY_DOLLAR = 100
PENNY_QUARTER = 25
PENNY_DIME = 10
PENNY_NICKEL = 5

# Inputs
name = input("Organizer name: ")
numGuests = int(input("Number of guests: "))
slicesGuest = int(input("Slices per guest: "))
pizzaPrice = float(input("Price per pizza: $"))
cash = int(input("Cash paid (whole dollars): $"))

# Calculations
from math import ceil
slicesNeeded = numGuests * slicesGuest
numPizzas = ceil(slicesNeeded / SLICES_PIZZA)
slicesLeft = (numPizzas * SLICES_PIZZA) - slicesNeeded
subtotal = numPizzas * pizzaPrice
total = subtotal * (1 + TAX_RATE)
change = cash - total
change = change * PENNY_DOLLAR
dollarsLeft = change // PENNY_DOLLAR
change = change - (dollarsLeft * PENNY_DOLLAR)
quartersLeft = change // PENNY_QUARTER
change = change - (quartersLeft * PENNY_QUARTER)
dimesLeft = change // PENNY_DIME
change = change - (dimesLeft * PENNY_DIME)
nickelsLeft = change // PENNY_NICKEL
change = change - (nickelsLeft * PENNY_NICKEL)
penniesLeft = change

# Print Planner
print("\n\n")
title = "PIZZA PARTY PLAN FOR " + name.upper()
borderTop = "=" * (len(title) + 5)
borderMid = "-" * (len(title) + 5)
print(borderTop)
print("Guests:%15d" % numGuests)
print("Slices needed:%8d" % slicesNeeded)
print("Pizzas to order:%6d" % numPizzas)
print("Leftover slices:%6d" % slicesLeft)
print(borderMid)
print("Subtotal:")
print(change)
print(dollarsLeft)
print(quartersLeft)
print(dimesLeft)
print(nickelsLeft)
print(penniesLeft)