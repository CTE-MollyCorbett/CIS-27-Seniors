# Section 11.12 - Input and Output, Part 1: User Input

# ------------- Example 1: Reading Text -------------
print("\n")
first = input("Enter your first name: ")
second = input("Enter your best friend's first name: ")
initials = first[0] + "&" + second[0]
print("Initials:", initials)

# ------------- Example 2: Reading Integers (Dumb Way) -------------
print("\n")
userInput = input("How many bottles are you buying? ")
bottles = int(userInput)

# ------------- Example 3: Reading Floats (Smart Way) -------------
price = float(input("Price per bottle: "))
total = bottles * price
print("Total Price: $" + str(total))

# ------------- Example 4: Why Conversion Matters -------------
print("\n")
a = input("Type a number: ")
b = input("Type another number: ")
print("Without converting:", a + b)
print("With converting:", int(a) + int(b))