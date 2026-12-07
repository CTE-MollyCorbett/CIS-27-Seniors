## Section 11.13 - Writing Simple Programs
# Vending Machine that gives change in dollars (coins) and quarters.

# 7-Step Process
# Step 1 - Understand The Problem: inputs = bill value, item price; outputs = dollar coins, quarters.
# Step 2 - Work An Example By Hand: $5, $2.25 item --> $2.75 change --> 275 pennies
#       --> 2 dollar coins, $0.75 left --> 3 quarters.
# Step 3 - Psuedocode
#       change due = 100 * bill value - item price in pennies
#       dollar coins = change due // 100
#       change due = change due % 100
#       quarters = change due // 25
# Step 4 - Variables & Constants: All Integers (use // and %)
# Step 5 - Turn Psuedocode into Python
# Step 6 - Add Input and Output
# Step 7 - Put it Together and Test with the Hand Example
# First Test Case: 5, 225
# Second Test Case: 7, 325
# Third Test Case: 10, 850
# Fourth Test Case: 25, 2225

print("\n============= Vending Machine Application =============")
# Constants
PENNIES_DOLLAR = 100
PENNIES_QUARTER = 25

# Input (Step 6)
billValue = int(input("Enter bill value (1 = $1 bill, 5 = $5 bill, etc.): "))
itemPrice = int(input("Enter item price in pennies: "))

# Computations
changeDue = PENNIES_DOLLAR * billValue - itemPrice
dollarCoins = changeDue // PENNIES_DOLLAR
changeDue = changeDue % PENNIES_DOLLAR
quarters = changeDue // PENNIES_QUARTER

# Output (Step 6)
print("\n")
print("Dollar coins: %6d" % dollarCoins)
print("Quarters:     %6d" % quarters)
print("=======================================================\n")