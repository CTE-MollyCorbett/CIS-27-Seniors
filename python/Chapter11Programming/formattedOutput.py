## Section 11.12 - Input and Output, Part 2: Formatted Output

price = 1.21596244315454
quantity = 24
item = "Soda"

# ------------- Unformatted vs Formatted -------------
print("Unformatted:", price)
print("Formatted:   %.2f" % price)

# ------------- Field Width: Right-justified in 10 characters -------------
print("[%10.2f]" % price)

# ------------- 3 Basic Specifiers -------------
print("%d" % quantity)
print("%f" % price)
print("%s" % item)

# ------------- Specifier Cheat Sheet (brackets show the field) -------------
print("[%5d]" % 24)             # [   24]
print("[%05d]" % 24)            # [00024]
print("[%+5d]" % 24)            # [  +24]
print("[%9s]" % "Price:")       # [   Price:]
print("[%-9s]" % "Price:")      # [Price:   ]
print("%d%%" % 50)              # 50%

# ------------- Several Values at Once: Use Parentheses, Matched Left to Right -------------
total = quantity * 1.25
print("Quantity: %d Total: %10.2f" % (quantity, total))

# ------------- A Neat Table: Left-Justify Labels, Right-Justify Numbers -------------
# Important for the game
print("\n")
print("%-10s %10d" % ("Quantity:", 24))
print("%-10s %10.2f" % ("Price:", 17.25))

# ------------- Formatting Also Fixes Round-Off Display Issues -------------
print("%2f" % (4.35 * 100))
print("%2.2f" % (4.35 * 100))