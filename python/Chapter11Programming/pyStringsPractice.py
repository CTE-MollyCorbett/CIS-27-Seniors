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
print("\n---------------- Part 2 - Concatenation and Repitition (11.8) ----------------")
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

# ---------------- Part 3 - Converting Between Numbers and Strings (11.8) ----------------
print("\n---------------- Part 3 - Converting Between Numbers and Strings (11.8) ----------------")
agentID = 1729
name = "Agent " + str(agentID)
print(name)
team = str(49) + "ers"
print(team)
price = float("17.29")
count = int("42")
print(price + 1)
print(count + 135)
print(int(" 1729 "))
print(int("45") * float("1.5"))
print("Hwy " + str(72))

print("\nWhat if data was stored wrong?")
# print(int("x42"))
# print(float("17x29"))

# ---------------- Part 4 - Strings and Characters (Indexing) (11.8) ----------------
print("\n---------------- Part 4 - Strings and Characters (Indexing) (11.8) ----------------")
# S h a y d e n
# 1 2 3 4 5 6 7
name = "Shayden"
# name = input("What is your first name? ")
first = name[0]
second = name[1]
last = name[len(name) - 1]
print("First letter: " + first + ". Second letter: " + second + ". Last letter: " + last + ".")

word = "Python"
# word = input("Type a word: ")
middle = word[len(word) // 2]
print(middle)

destination = "Eiffel Tower"
print(destination[0] + " " + destination[7])            # Build an algorithm eventually

name = "Ryan"
# print(name[4])              # Index Error - No index of 4
print(name[len(name) - 1])

# ---------------- Part 5 - Unicode ----------------
print(chr(2766))
print(ord("ↂ"))
print(chr(9733))
print(ord("❦"))