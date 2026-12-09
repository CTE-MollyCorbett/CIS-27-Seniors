# 11.27.9 Allow for quarters in the vending machine
print("\n============= Vending Machine Application =============")
# Constants
PENNIES_DOLLAR = 100
PENNIES_QUARTER = 25

# Input (Step 6)
billValue = int(input("Enter bill value (1 = $1 bill, 5 = $5 bill, etc.): "))
coinValue = PENNIES_QUARTER * float(input("Enter number of quarters: "))
itemPrice = PENNIES_DOLLAR * float(input("Enter item price: "))

# Computations
changeDue = ((PENNIES_DOLLAR * billValue) + coinValue) - itemPrice
dollarCoins = changeDue // PENNIES_DOLLAR
changeDue = changeDue % PENNIES_DOLLAR
quarters = changeDue // PENNIES_QUARTER

# Output (Step 6)
print("\n")
print("Dollar coins: %6d" % dollarCoins)
print("Quarters:     %6d" % quarters)
print("=======================================================\n")