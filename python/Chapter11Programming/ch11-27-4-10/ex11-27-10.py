## 11.27.10 Hybrid Car vs Gas Car
# Inputs: Cost of new car, miles/year, gas price, mpg, resale value after 5 years
# Output: Total cost of owning the car for five years (no financing)
carPrice = float(input("Enter the price of a hybrid car: "))
mpy = float(input("Enter the miles driven per year: "))
mpg = float(input("Enter the miles per gallon of a hybrid car: "))
gasPrice = float(input("Enter the price of gas: "))
resale = float(input("Enter the resale price of a hybrid car: "))

# Calculations
# Gallons of gas per year = mpy / mpg
# Cost of gas per year = gas price * gallons of gas per year
# Total cost of gas = costgpy * 5
# Total cost of car = buying price + total cost of gas
# Net cost of a hybrid = total cost - resale profit
# mpy = 15,000
# gas price = $3.79/gal

gpy = mpy / mpg
costgpy = gasPrice * gpy
totalGasPrice = costgpy * 5
totalCost = carPrice + totalGasPrice
netCost = totalCost - resale
print("Total cost of buying a hybrid car: $%12.4f" % totalCost)
print("Net cost of buying a hybrid car: $%12.4f" % netCost)
# Test 1: price = 20,000 mpy = 15,000 mpg = 27 gas = 3.79 resale = 12,500.
#       Should be: 30527.7778 and 18027.7778
#       Passed