import random
from card import Card

class Deck:
    def __init__(self):
        self.reset()

    def reset(self):
        suits = ['♠', '♥', '♦', '♣']
        ranks = range(2, 15)
        self.cards = [Card(rank, suit) for suit in suits for rank in ranks]

    def shuffle(self):
        random.shuffle(self.cards)

    def deal_hand(self, n=3):
        if len(self.cards) < n:
            raise ValueError("Not enough cards in deck")
        hand = random.sample(self.cards, n)
        for card in hand:
            self.cards.remove(card)
        return hand