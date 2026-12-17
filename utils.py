from steam_client.steam import Steam
from steam_client.utils import steam_from_registry
import csv
import json
import re

# reading game file contents, reading stored data in autosensdata.csv
def getFromFile(columnToGet, gameId):
    with open("autosensdata.csv", newline="") as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if row[0] == gameId:
                return row[columnToGet]
        return "game not found"

# write to autosensdata.csv to add games to the list or update values of existing ones
def updateSensData(gameId, gameTitle, mult, gameFilePath):
    with open("autosensdata.csv", "a", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([gameId, gameTitle, mult, gameFilePath])

# gets game title from csv
def getGameTitleById(gameId):
    return getFromFile(1, gameId) # column 1 in the csv file contains game name

# gets scaler from base sensitivity from csv
def getMultiplierById(gameId):
    return getFromFile(2, gameId) # column 2 in the csv file contains game's sensitivity multiplier from base

# gets game file path from csv
def getFilePathById(gameId):
    return getFromFile(3, gameId) # column 3 in the csv file contains filepaths

# gets sensitivity from json that every other sensitivity is scaled from
def getBaseSens():
    with open("basesens.json") as f:
        baseGame = json.load(f)
        return baseGame["baseId"], baseGame["baseSens"]

#gets game sensitivity from game files
def getSensFromGameFilesById(gameId):
    filePath = getFilePathById(gameId)
    
    with open(filePath, encoding="utf-8", errors="ignore") as f:
        settings = f.read()

    pattern = re.compile(rf'^\s*{re.escape("mouse_sensitivity")}\s*[=\s]\s*"?([-\d.]+)"?', re.MULTILINE)
    match = pattern.search(settings)
    sens = float(match.group(1)) if match else None
    return sens

# update the base sensitivity
def setBaseSens(sens):
    with open("basesens.json") as f:
        data = json.load(f)
    data["baseSens"] = sens
    with open("basesens.json", "w") as f:
        json.dump(data, f)

# set the sensitivity scaled from base sens
def setSensByIdFromBase(gameId):
    baseId, baseSens = getBaseSens()
    filePath = getFilePathById(gameId)
    gameMultiplier = getMultiplierById(gameId)

    newSens = baseSens * float(gameMultiplier)
    
    saveSens(gameId, newSens)

# save sensitivity to game file
def saveSens(gameId, sens):
    filePath = getFilePathById(gameId)
    
    with open(filePath, encoding="utf-8", errors="ignore") as f:
        settings = f.read()

    pattern = re.compile(rf'(^\s*mouse_sensitivity\s*[=\s]\s*"?)[-\d.]+', re.MULTILINE)
    newSettings = pattern.sub(lambda m: m.group(1) + str(sens), settings)
    
    with open(filePath, "w", encoding="utf-8") as f:
        f.write(newSettings)

# find steam's file path
def getSteamInstall():
    pass

#find all steam games currently installed using steam-client library
def getSteamGames():
    gamesList = dict()

    from steam_client.utils import steam_from_registry
    steam = steam_from_registry()

    for game in steam.library.games():
        gamesList[game.appid] = game.name

    return gamesList


# check steam file paths from steam
def getFilePaths():
    pass

# obtain a new games multiplier from the internet
def getNewGameMultiplierValue():
    pass



