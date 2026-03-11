from game import Game
from utils import generate_unique_rookie_name
import random

class League:
    def __init__(self, teams, season_games=1):
        self.teams = teams
        self.season_games = season_games
        self.champion_history = []
        self.rookies = []

    # -------------------------
    # Simulate multiple seasons
    # -------------------------
    def simulate_franchise(self, seasons=3):
        for season_num in range(1, seasons + 1):
            print("\n" + "="*25)
            print(f"       SEASON {season_num}")
            print("="*25 + "\n")
            
            # Reset stats for new season
            for t in self.teams:
                t.wins = 0
                t.losses = 0
                t.points_scored = 0
                t.points_allowed = 0
                for p in t.players:
                    p.total_points = 0
                    p.total_rebounds = 0
                    p.total_assists = 0
                    p.injured = False
                    p.games_missed = 0
            
            self.play_regular_season()
            champion = self.play_playoffs()
            self.season_mvp()
            self.rookie_draft()
            # Track champion history
            self.champion_history.append(champion.name)

    # -------------------------
    # Regular Season
    # -------------------------
    def play_regular_season(self):
        print("\n=== Regular Season Start ===\n")
        for _ in range(self.season_games):
            for i in range(len(self.teams)):
                for j in range(i + 1, len(self.teams)):
                    Game(self.teams[i], self.teams[j]).simulate_game()
        
        # Print standings
        print("\n=== Final Standings ===")
        print(f"{'Team':<12}{'W':<4}{'L':<4}")
        for t in sorted(self.teams, key=lambda x: x.wins, reverse=True):
            print(f"{t.name:<12}{t.wins:<4}{t.losses:<4}")
        print()

        # Optional: random trades after season
        self.perform_trades()

    # -------------------------
    # Random Trades
    # -------------------------
    def perform_trades(self):
        if len(self.teams) < 2:
            return
        t1, t2 = random.sample(self.teams, 2)
        p1 = random.choice(t1.players)
        p2 = random.choice(t2.players)
        t1.players.remove(p1)
        t2.players.remove(p2)
        t1.players.append(p2)
        t2.players.append(p1)
        print(f"TRADE: {t1.name} traded {p1.name} for {p2.name} from {t2.name}\n")

    # -------------------------
    # Playoffs (Top 4 teams)
    # -------------------------
    def play_playoffs(self):
        print("\n=== Playoffs Start ===\n")
        sorted_teams = sorted(self.teams, key=lambda t: t.wins, reverse=True)
        top4 = sorted_teams[:4]

        # Semifinals
        sf_winners = []
        print("--- Semifinals ---\n")
        sf_matches = [(top4[0], top4[3]), (top4[1], top4[2])]
        for t1, t2 in sf_matches:
            print(f"Semifinal: {t1.name} vs {t2.name}")
            winner = self.simulate_series(t1, t2)
            sf_winners.append(winner)
            print()

        # Finals
        print("--- Finals ---\n")
        champion = self.simulate_series(sf_winners[0], sf_winners[1])
        print(f"🎉 Champion: {champion.name} 🎉\n")
        return champion

    # -------------------------
    # Best-of-7 Series Simulation
    # -------------------------
    def simulate_series(self, team1, team2):
        t1_wins, t2_wins = 0, 0
        game_num = 1
        while t1_wins < 4 and t2_wins < 4:
            score1, score2 = Game(team1, team2).simulate_game()
            if score1 > score2:
                t1_wins += 1
            else:
                t2_wins += 1
            game_num += 1
        winner = team1 if t1_wins == 4 else team2
        print(f"🏆 Series Winner: {winner.name} ({t1_wins}-{t2_wins})")
        return winner

    # -------------------------
    # Season MVP
    # -------------------------
    def season_mvp(self):
        all_players = [p for t in self.teams for p in t.players]
        mvp = max(all_players, key=lambda p: p.total_points)

        print(f"\n🌟 Season MVP: {mvp.name} with {mvp.total_points} points!\n")
        print("🏀 Full Season Stat Line:")
        
        
        ppg = mvp.total_points / 14  # approximate per game
        rpg = mvp.total_rebounds / 14
        apg = mvp.total_assists / 14
        print(f"{mvp.name} - {ppg:.1f} PPG, {rpg:.1f} RPG, {apg:.1f} APG, "
              f"FG%: {mvp.fg_pct:.2f}, 3P%: {mvp.three_pt_pct:.2f}\n")

    # -------------------------
    # Rookie Draft
    # -------------------------
    def rookie_draft(self):
        existing_names = set()
        self.rookies = [generate_unique_rookie_name(existing_names) for _ in self.teams]
        print("🏀 Rookie Drafts:")
        for i, rookie in enumerate(self.rookies):
            print(f"{self.teams[i].name} drafted {rookie}")
        print("\n" + "="*40 + "\n")

    # -------------------------
    # Display Franchise History
    # -------------------------
    def franchise_history(self):
        print("=== Franchise History ===")
        print(f"{'Season':<8}{'Champion':<12}{'MVP':<20}{'Points':<6}")
        for i, champ in enumerate(self.champion_history, 1):
            # Placeholder: In full implementation, track MVP per season
            print(f"{i:<8}{champ:<12}{'MVP Name':<20}{'Points':<6}")
        print()