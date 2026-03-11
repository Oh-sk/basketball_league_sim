import random

class Player:
    def __init__(self, name, ppg, rpg, apg, fg_pct, three_pt_pct, age=25):
        self.name = name
        self.ppg = ppg
        self.rpg = rpg
        self.apg = apg
        self.fg_pct = fg_pct
        self.three_pt_pct = three_pt_pct
        self.total_points = 0
        self.total_rebounds = 0
        self.total_assists = 0
        self.injured = False
        self.games_missed = 0
        self.age = age

    def play_game(self):
        if self.injured:
            self.games_missed -= 1
            if self.games_missed <= 0:
                self.injured = False
            return 0, 0, 0

        pts = max(0, int(random.gauss(self.ppg, 5)))
        reb = max(0, int(random.gauss(self.rpg, 2)))
        ast = max(0, int(random.gauss(self.apg, 2)))

        # Random injuries (2% chance)
        if random.random() < 0.02:
            self.injured = True
            self.games_missed = random.randint(1, 3)
            print(f"⚠️ {self.name} got injured for {self.games_missed} games!")

        self.total_points += pts
        self.total_rebounds += reb
        self.total_assists += ast
        return pts, reb, ast

    def offseason_progression(self):
        self.age += 1
        self.ppg *= random.uniform(0.95, 1.05)
        self.rpg *= random.uniform(0.95, 1.05)
        self.apg *= random.uniform(0.95, 1.05)

    def stat_line(self):
        games_played = max(1, self.total_points // max(1, int(self.ppg)))
        return f"{self.name} - {self.ppg:.1f} PPG, {self.rpg:.1f} RPG, {self.apg:.1f} APG, FG%: {self.fg_pct:.2f}, 3P%: {self.three_pt_pct:.2f}"