int1 = int(input("Enter an integer: "))
int2 = int(input("Enter a second integer: "))
intSum = int1 + int2
print("Sum:%22d" % intSum)
intDif = int1 - int2
print("Difference:%15d" % intDif)
intProd = int1 * int2
print("Product:%18d" % intProd)
intAvg = (int1 + int2) / 2
print("Average: %19.2f" % intAvg)
intDist = abs(int1 - int2)
print("Distance:%16d" % intDist)
intMax = max(int1, int2)
print("Maximum:%17d" % intMax)
intMin = min(int1, int2)
print("Minimum:%17d" % intMin)

# 11.27.5 Align the outputs of 11.27.4