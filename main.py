# Class for Player
class Player:
    def __init__(self, playerName, playerPosition):
        self.playerName = playerName
        self.playerPosition = playerPosition


# Class for NFL Team
class NFLTeam:
    def __init__(self, teamName, playerList):
        self.teamName = teamName
        self.playerList = playerList

    def printTeam(self):
        print(f"Team: {self.teamName}")
        for player in self.playerList:
            print(f"{player.playerName} - {player.playerPosition}")


# Create players
player1 = Player("Joe Montana", "QB")
player2 = Player("Barry Sanders", "RB")
player3 = Player("Jerry Rice", "WR")
player4 = Player("Graham Gano", "K")

# Add players to list
playerList = [player1, player2, player3, player4]

# Create team
team = NFLTeam("49ers", playerList)

# Print output
team.printTeam()