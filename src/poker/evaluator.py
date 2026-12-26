from collections import Counter
from src.poker.cards import Card

HAND_NAMES = {
    0: "Carta Alta",
    1: "Un Par",
    2: "Doble Par",
    3: "Trío",
    4: "Escalera",
    5: "Color",
    6: "Full House",
    7: "Póker",
    8: "Escalera de Color",
    9: "Escalera Real",
}


def evaluate_hand(cards: list[Card]) -> int:
    """Evalúa una mano de 5 cartas y devuelve su clase (0 a 9)."""
    if len(cards) != 5:
        raise ValueError("Se requieren exactamente 5 cartas para evaluar la mano.")

    ranks = sorted([c.rank for c in cards])
    suits = [c.suit for c in cards]

    is_flush = len(set(suits)) == 1
    counts = sorted(Counter(ranks).values(), reverse=True)

    # Detectar escalera (normal, baja A-2-3-4-5 o alta 10-J-Q-K-A)
    is_royal = ranks == [1, 10, 11, 12, 13]
    is_straight = (len(set(ranks)) == 5 and (ranks[-1] - ranks[0] == 4)) or is_royal

    if is_flush and is_royal:
        return 9  # Escalera Real
    if is_flush and is_straight:
        return 8  # Escalera de Color
    if counts == [4, 1]:
        return 7  # Póker
    if counts == [3, 2]:
        return 6  # Full House
    if is_flush:
        return 5  # Color
    if is_straight:
        return 4  # Escalera
    if counts == [3, 1, 1]:
        return 3  # Trío
    if counts == [2, 2, 1]:
        return 2  # Doble Par
    if counts == [2, 1, 1, 1]:
        return 1  # Un Par
    return 0      # Carta Alta