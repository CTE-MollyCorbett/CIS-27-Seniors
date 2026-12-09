# 11.27.6 Prompt for measurement in meters, then convert to miles, feet, inches.
KILOMETER = 0.001
FOOT = 3.28084
INCHES = 39.3701

measure = float(input("Enter a measurement in meters: "))
measureKilo = measure * KILOMETER
measureFoot = measure * FOOT
measureInch = measure * INCHES
print("In kilometers:%12.4f" % measureKilo)
print("In feet:%18.4f" % measureFoot)
print("In inches:%16.4f" % measureInch)