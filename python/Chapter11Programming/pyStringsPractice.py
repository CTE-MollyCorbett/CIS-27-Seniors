# Chapter 11.8 - 11.11
# Strings, Character Values, Escape Sequences, and Unicode

# ---------------- Part 1 - String Literals and Length (11.8) ----------------
print("---------------- Part 1 - String Literals and Length (11.8) ----------------")
greeting = "Hello"
reply = 'Hi there!'
message = 'He said "Hello"'
contraction = "It's Monday"

print(greeting)
print(reply)
print(message)
print(contraction)
print("World!")
print(len("World!"))
print(reply)
print(len(reply))

empty = ""
print(empty)
print(len(empty))
print(" ")
print(len(" "))

# ---------------- Part 2 - Concatenation and Repitition (11.8) ----------------
print("\n ---------------- Part 2 - Concatenation and Repitition (11.8) ----------------")
firstName = "Jacob"         # Paul
lastName = "Fuckhead"       # Vile
print(firstName + lastName)
print(firstName + " " + lastName)
print(firstName, lastName)

equals = "=" * 30
print(equals)
print("Echo..." * 5)
print("ab" + "cd")
print("cat" + " " + "dog")
