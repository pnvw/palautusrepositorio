class TennisGame:
    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player):
        if player == "player1":
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):
        if self.has_tied_score():
            return self.get_tied_score()

        if self.has_advantage_or_winner():
            return self.get_advantage_or_winner()

        return self.get_regular_score()

    def has_tied_score(self):
        return self.player1_score == self.player2_score

    def has_advantage_or_winner(self):
        return self.player1_score >= 4 or self.player2_score >= 4
    
    def get_tied_score(self):
        if self.player1_score == 0:
            return "Love-All"
        elif self.player1_score == 1:
            return "Fifteen-All"
        elif self.player1_score == 2:
            return "Thirty-All"
        else:
            return "Deuce"

    def get_advantage_or_winner(self):
        score_difference = self.player1_score - self.player2_score

        if score_difference == 1:
            return "Advantage player1"
        elif score_difference == -1:
            return "Advantage player2"
        elif score_difference >= 2:
            return "Win for player1"
        else:
            return "Win for player2"
    
    def get_regular_score(self):
        player1_score_name = self.get_score_name(self.player1_score)
        player2_score_name = self.get_score_name(self.player2_score)

        return F"{player1_score_name}-{player2_score_name}"

    def get_score_name(self, player_score):
        score_names = ["Love", "Fifteen", "Thirty", "Forty"]
        return score_names[player_score]
