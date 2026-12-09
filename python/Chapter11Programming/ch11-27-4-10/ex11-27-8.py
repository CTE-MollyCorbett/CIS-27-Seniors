# 11.27.8 Ask for side lengths of rectangle, then print area, perimeter, length of diagonal
width = int(input("Enter the width of a rectangle: "))
length = int(input("Enter the length of a rectangle: "))

from math import sqrt
area = width * length
perimeter = (2 * width) + (2 * length)
diagonal = sqrt((width ** 2) + (length ** 2))
print("Area:", area)
print("Perimeter:", perimeter)
print("Diagonal:", round(diagonal, 2))