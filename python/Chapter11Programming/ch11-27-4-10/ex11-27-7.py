# 11.27.7 Prompt for radius then print area, circumference, volume, and surface area.
radius = int(input("Enter a radius: "))
from math import pi
areaC = pi * (radius ** 2)
circum = 2 * pi * radius
volume = (4 / 3) * pi * (radius ** 3)
areaS = 4 * pi * (radius ** 2)

print("The area of a circle with radius", radius, "is", round(areaC, 2))
print("The circumference of a circle with radius", radius, "is", round(circum, 2))
print("The volume of a sphere with radius", radius, "is", round(volume, 2))
print("The surface area of a sphere with radius", radius, "is", round(areaS, 2))