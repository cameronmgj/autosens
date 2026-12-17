import utils
# check if there are new games in the list from steam
def checkNewGames():
    pass

# calculate the sensitivity for a new game based on the stored sensitivity
# constant and multiplier for the new game
def calculateGameMouseSpeed():
    pass

# write to game cvars/data file to edit mouse sensitivity setting value
def editGameSetting():
    pass

# if the game file is not where it should be stored, request user input
def gameFileNotFound():
    pass

# if the steam library file is not found, request user input
def steamNotFound():
    pass

def main():
    pass


steamGamesList = utils.getSteamGames()
print("steam games:", steamGamesList)

falloutId = "38400"
falloutFilePath = utils.getFilePathById(falloutId)
print("fallout file path:", falloutFilePath)

print("fallout sens from game files:", utils.getSensFromGameFilesById(falloutId))
utils.setSensByIdFromBase(falloutId) # sets fallouts sens in csv, scaled on the base sens
print("fallout sens multiplier:", utils.getMultiplierById(falloutId))

newSens = float(input("new base sens: "))
utils.setBaseSens(newSens)
#THEN UPDATE ALL GAMES SENSITIVITIES IN THEIR GAME FILES
utils.setSensByIdFromBase(falloutId)
print("updated fallout sens stored in game files:", utils.getSensFromGameFilesById(falloutId))
