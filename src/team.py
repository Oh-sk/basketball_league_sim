from player import Player
import random

class Team:
    def __init__(self, name, players):
        self.name = name
        self.players = players
        self.wins = 0
        self.losses = 0
        self.points_scored = 0
        self.points_allowed = 0

    def play_game(self, opponent):
        team_score = 0
        opp_score = 0

        # Track top performers
        top_player = None
        top_pts = -1

        # Team players
        for p in self.players:
            pts, reb, ast = p.play_game()
            team_score += pts
            if pts > top_pts:
                top_player = p
                top_pts, top_reb, top_ast = pts, reb, ast

        # Opponent players
        for p in opponent.players:
            pts, reb, ast = p.play_game()
            opp_score += pts
            if pts > top_pts:
                top_player = p
                top_pts, top_reb, top_ast = pts, reb, ast

        # Update stats
        self.points_scored += team_score
        self.points_allowed += opp_score
        opponent.points_scored += opp_score
        opponent.points_allowed += team_score

        # Determine winner
        if team_score > opp_score:
            self.wins += 1
            opponent.losses += 1
            winner = self.name
        else:
            opponent.wins += 1
            self.losses += 1
            winner = opponent.name

        # Print results with spacing
        print(f"\n🏀 {self.name} {team_score} - {opponent.name} {opp_score} → Winner: {winner}")
        print(f"Top Performer: {top_player.name} - {top_pts} PTS, {top_reb} REB, {top_ast} AST\n")

        return team_score, opp_score