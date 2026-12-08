## Practice 4 - Integers
# Prompt for two integers (int1 and int2)
# Print sum
# Print difference
# Print product
# Print average
# Print distance
# Print max (Python built-in)
# Print min (Python built-in)
# Test 1: 2 and 5
# Test 2: 5 and 89
# Test 3: 6 and 11

int1 = int(input("Enter an integer: "))
int2 = int(input("Enter a second integer: "))
intSum = int1 + int2
print("The sum of the two integers is:", intSum)
intDif = int1 - int2
print("The difference of the two integers is:", intDif)
intProd = int1 * int2
print("The product of the two integers is:", intProd)
intAvg = (int1 + int2) / 2
print("The average of the two integers is: %.2f" % intAvg)
intDist = abs(int1 - int2)
print("The distance betweent the two integers is:", intDist)
intMax = max(int1, int2)
print("The larger integer is:", intMax)
intMin = min(int1, int2)
print("The smaller integer is:", intMin)