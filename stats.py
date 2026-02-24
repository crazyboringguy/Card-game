from deck import Deck
from hand_evaluator import evaluate_hand

def simulate(rounds):
    counts = {
        "Trail": 0,
        "Sequence": 0,
        "Pair": 0,
        "High Card": 0
    }

    for _ in range(rounds):
        deck = Deck()
        deck.shuffle()
        hand = deck.deal_hand()
        result = evaluate_hand(hand)
        counts[result] += 1

    print("\nResults:")
    for hand, count in counts.items():
        probability = count / rounds
        print(f"{hand}: {count} ({probability:.5f})")


if __name__ == "__main__":
    try:
        rounds = int(input("Enter number of deals to simulate: "))
        if rounds <= 0:
            raise ValueError
        simulate(rounds)
    except ValueError:
        print("Please enter a valid positive integer.")