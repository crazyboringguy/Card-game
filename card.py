class Card:
    def __init__(self, rank, suit):
        self.rank = rank    # 2–14 (Ace = 14)
        self.suit = suit    # ♠ ♥ ♦ ♣

    def __repr__(self):
        rank_map = {11: "i", 12: "d", 13: "h", 14: "y"}
        return f"{rank_map.get(self.rank, self.rank)}{self.suit}"