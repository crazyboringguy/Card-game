def evaluate_hand(cards):
    ranks = sorted(card.rank for card in cards)
    rank_counts = {}

    for r in ranks:
        rank_counts[r] = rank_counts.get(r, 0) + 1

    # Trail (Three of a kind)
    if len(rank_counts) == 1:
        return "Trail"

    # Sequence (Straight)
    if ranks == [2, 3, 14]:  # A-2-3
        return "Sequence"
    if ranks[2] - ranks[1] == 1 and ranks[1] - ranks[0] == 1:
        return "Sequence"

    # Pair
    if len(rank_counts) == 2:
        return "Pair"

    # High Card
    return "High Card"