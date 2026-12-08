## Section 11.14 - Worked Example: Computing the Cost of Stamps
# A stamp machine takes dollar bills, gives first-class stamps, and returns the change as penny stamps.

# 7-Step Process
# Step 1 - Understand The Problem: inputs = ; outputs = 
# Step 2 - Work An Example By Hand: $1.00 with 40-cent stamps
#       100 // 49 = 2 first-class stamps
#       100 - 2 * 49 = 2 penny stamps
# Step 3 - Psuedocode
#       Read the number of dollars from user
#       Turn the number of dollars to pennies
#       First-class pennies = pennies // stamp price
#       Change = pennies - first-class stamps * stamp price
#       Print the number of first-class stamps
#       Print the number of penny stamps
# Step 4 - Variables & Constants: All Integers (use // and %)
# Step 5 - Turn Psuedocode into Python
# Step 6 - Add Input and Output
# Step 7 - Put it Together and Test with the Hand Example
# First Test Case: 5
# Second Test Case: 1
# Third Test Case: 10
# Fourth Test Case: 300

# First-class stamps are 49 cents
FIRST_CLASS_PRICE = 49
PENNY_DOLLAR = 100

print("\n")
dollars = int(input("Enter number of dollars: "))
numFirstStamps = dollars * PENNY_DOLLAR // FIRST_CLASS_PRICE
change = PENNY_DOLLAR * dollars - numFirstStamps * FIRST_CLASS_PRICE
print("First class stamps: %7d" % numFirstStamps)
print("Penny stamps: %13d" % change)
print("\n")