from player import Player
from team import Team
from league import League

# ---------------------------
# Create Teams and Players
# ---------------------------
lakers = [
    Player("LeBron James", 27, 7, 7, 0.51, 0.34),
    Player("Anthony Davis", 24, 10, 3, 0.53, 0.30),
    Player("Russell Westbrook", 22, 8, 8, 0.45, 0.28)
]

nets = [
    Player("Kevin Durant", 29, 7, 5, 0.52, 0.38),
    Player("Kyrie Irving", 25, 4, 6, 0.49, 0.36),
    Player("Ben Simmons", 15, 9, 7, 0.42, 0.20)
]

bucks = [
    Player("Giannis Antetokounmpo", 28, 11, 6, 0.56, 0.25),
    Player("Khris Middleton", 22, 6, 5, 0.48, 0.37),
    Player("Jrue Holiday", 20, 5, 8, 0.46, 0.33)
]

suns = [
    Player("Devin Booker", 26, 4, 6, 0.50, 0.35),
    Player("Chris Paul", 16, 4, 9, 0.48, 0.32),
    Player("Deandre Ayton", 15, 10, 2, 0.55, 0.20)
]

celtics = [
    Player("Jayson Tatum", 28, 7, 4, 0.51, 0.39),
    Player("Jaylen Brown", 24, 6, 3, 0.49, 0.35),
    Player("Marcus Smart", 15, 5, 6, 0.44, 0.30)
]

warriors = [
    Player("Stephen Curry", 30, 5, 6, 0.48, 0.42),
    Player("Klay Thompson", 22, 4, 3, 0.47, 0.41),
    Player("Draymond Green", 10, 8, 7, 0.45, 0.25)
]

teams = [
    Team("Lakers", lakers),
    Team("Nets", nets),
    Team("Bucks", bucks),
    Team("Suns", suns),
    Team("Celtics", celtics),
    Team("Warriors", warriors)
]

# ---------------------------
# Run Franchise Simulation
# ---------------------------
if __name__ == "__main__":
    league = League(teams)
    league.simulate_franchise(seasons=3)