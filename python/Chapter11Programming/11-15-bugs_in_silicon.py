## Section XXXX - Title
# Description of problem

# 7-Step Process
# Step 1 - Understand The Problem: inputs = outputs = 
# Step 2 - Work An Example By Hand: 
# Step 3 - Psuedocode
#       Place psuedocode here...
# Step 4 - Variables & Constants: All Integers (use // and %)
# Step 5 - Turn Psuedocode into Python
# Step 6 - Add Input and Output
# Step 7 - Put it Together and Test with the Hand Example
# First Test Case: 
# Second Test Case: 
# Third Test Case: 
# Fourth Test Case: 

# --------------------- The Pentium test (1994) ---------------------
# Mathemetically this is exactly 0
# A correct processor gives it 0; the flawed Pentium returned 256
x = 4195835
y = 3145727
result = x - (x / y) * y
print("4195835 - (4195835 / 3145727) * 3145727 =", result)
print("Formatted to 2 places: %.2f" % result)

# --------------------- Normal Roundoff is NOT a hardware bug ---------------------
# These tiny errors happen on every correct processor, because most
# decimals have no exact binary form
print("\nNormal Roundoff is NOT a hardware bug")
print(0.1 + 0.2)                # 0.300000000000000004
print("%.2f" % (0.1 + 0.2))     # 0.30
print(4.35 * 100)               # 434.9999999999999994, not 345

# --------------------- Scale of the Problem ---------------------
print("\nScale of the Problem")
REPLACEMENT_COST = 475000000            # Amount of money Intel spent replacing faulty chips
print("Intel's replacement cost: $%d" % REPLACEMENT_COST)
print("In millions: $%3.0f million" % (REPLACEMENT_COST / 1000000))

# ---------------------  ---------------------