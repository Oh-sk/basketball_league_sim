from team import Team

class Game:
    def __init__(self, team1: Team, team2: Team):
        self.team1 = team1
        self.team2 = team2

    def simulate_game(self):
        return self.team1.play_game(self.team2)