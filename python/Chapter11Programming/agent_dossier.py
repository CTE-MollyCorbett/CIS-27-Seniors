## Molly Corbet: TOP SECRET AGENT DOSSIER                       12/1/2026

# Data Storage + Variables
agentFirst = "Blurry"
agentLast = "Face"
agentID = 21
clearanceText = " 7 "
missionCity = "Hanoi"
missionNote = ""
# missionCode = 9733 (star), 8578 (circle roman numeral), or 10086 (floral heart)

# Frame the Dossier Title
title = "TOP SECRET AGENT DOSSIER"
border = "#" * (len(title) + 4)

# Building the Codename and Email
codeName = agentLast.upper() + "-" + str(agentID)
email = (agentFirst + "." + agentLast).lower() + "@agency.gov"