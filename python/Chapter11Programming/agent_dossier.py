## Molly Corbet: TOP SECRET AGENT DOSSIER                       12/1/2026

# Data Storage + Variables
agentFirst = "Blurry"
agentLast = "Face"
agentID = 21
clearanceText = " 7 "
missionCity = "Hanoi"
missionNote = "In Hanoi, go to the Silk Road and buy three lengths of red thread, tie one around your wrist and connect it with another around the wrist of the target. Then, cross the red bridge on the Red River, cut the string, and return to the heart of Hanoi at the lakeside pagoda. Prepare to leave Hanoi from there."
missionCode = chr(10086)

# Frame the Dossier Title
title = "TOP SECRET AGENT DOSSIER"
border = "#" * (len(title) + 4)
print("\n\n")
print(border)
print("# " + title.upper() + " #")
print(border)

# Building the Codename and Email
codename = agentLast.upper() + "-" + str(agentID)
email = (agentFirst + "." + agentLast).lower() + "@agency.gov"
print("\nAgent Name: " + agentFirst + " " + agentLast)
print("Agent Codename: " + codename)
print("Agent Email: " + email)

# Initials, last letter of last name, and middle of the codename.
initial = agentFirst[0] + agentLast[0]
lastLetter = agentLast[len(agentLast) - 1]
midLetter = codename[len(codename) // 2]
print("Agent Initials: " + initial)
print("Last Letter of Last Name: " + lastLetter)
print("Middle Letter of Codename: " + midLetter)

# Converting strings and integers
clearanceInt = int(clearanceText)
clearanceInc = clearanceInt + 1
print("Clearance: Level " + str(clearanceInt) + "(Next Level: " + str(clearanceInc) + ")")

# Encrypting the initials
iniOrd1 = ord(agentFirst[0])
iniOrd2 = ord(agentLast[0])
iniCrypt = chr(iniOrd1 + 1) + chr(iniOrd2 + 1)
print("Initial Codes: " + str(iniOrd1) + " " + str(iniOrd2))
print("Encrypted Initials: " + str(iniCrypt))

# Redact the city name with replace()
print(missionNote.replace("Hanoi", "[REDACTED]"))

# Escape sequences
print("Handler says: \"Follow instructions EXACTLY.\"")
print("C:\\Agency\\Dossiers\\" + codename + ".txt")
print("\n\n")

# Unicode and footer
print(missionCode + " CLASSIFIED " + missionCode + " (symbol code: " + str(ord(missionCode)) + ")")
print(border)