## Senior Badge Builder
# Builds a printable class badge from a few pieces of data.
# No input, all hard-coded

# ---------------- STEP 1: Store the Data (String Literals) ----------------
firstName = "Molly"
lastName = "Corbett"
gradYear = 2027
program = "Computer & Information Science"
motto = "FIO - Figure It Out"
idText = " 3981 "

# ---------------- STEP 2: Build Names with Indexing, Methods, and Concatenation ----------------
fullName = firstName + " " + lastName
initials = firstName[0] + lastName[0]
lastLetter = lastName[-1]           # or lastName[len(lastName) - 1]
# Username = first initial + last name all lowercase + last two digits of grad year
# gradYear needs to be converted to a string
yearText = str(gradYear)
username = (firstName[0] + lastName).lower() + yearText[-2] + yearText[-1]

# ---------------- STEP 3: Convert between numbers and strings ----------------
studentID = int(idText)
badgeNumber = studentID * 10 * 7
badgeLabel = "Badge #" + str(badgeNumber)

# ---------------- STEP $: Character codes wwith ord() and chr() ----------------
firstCode = ord(initials[0])
nextLetter = chr(firstCode + 1)
secretCode = chr(ord(initials[0]) + 3) + chr(ord(initials[1]) + 3)

# ---------------- STEP 5: Print the Badge (Repetition, escape sequences, Unicode) ----------------
title = "✶ Class of " + yearText + " ✶"
border = "=" * (len(program) + 15)
print("\n\n")
print(border)
print(title.upper())
print(border + "\n")

print("Name:     " + fullName.upper())
print("Initials: " + initials + "   (last leter of last name: " + lastLetter + ")")
print("Username: " + username)
print("Program:  " + program)
print(badgeLabel)
print("Motto:    \"" + motto + "\"")
print(border)
print("Secret Code: " + secretCode + "\nCode for " + initials[0] + " is " +
      str(firstCode) + ", next letter is " + nextLetter)
print("Send to C:\\Badges\\" + username + ".txt")
print("The star symbol has Unicode code " + str(ord("✶")))
print("Name length: " + str(len(fullName)) + " characters (the space counts)")
print("\n\n")