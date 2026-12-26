from dataclasses import dataclass
import random

SUITS = {
    1: "♥",  # Corazones
    2: "♠",  # Picas
    3: "♦",  # Diamantes
    4: "♣",  # Tréboles
}

RANKS = {
    1: "A",
    2: "2",
    3: "3",
    4: "4",
    5: "5",
    6: "6",
    7: "7",
    8: "8",
    9: "9",
    10: "10",
    11: "J",
    12: "Q",
    13: "K",
}


@dataclass(frozen=True)
class Card:
    suit: int  # 1..4
    rank: int  # 1..13

    def __str__(self) -> str:
        return f"{RANKS[self.rank]}{SUITS[self.suit]}"

    def to_tuple(self) -> tuple[int, int]:
        return (self.suit, self.rank)


def create_deck(excluded_cards: list[Card] | None = None) -> list[Card]:
    """Genera una baraja de 52 cartas excluyendo las que ya salieron."""
    excluded = set(excluded_cards) if excluded_cards else set()
    return [
        Card(suit=s, rank=r)
        for s in range(1, 5)
        for r in range(1, 14)
        if Card(suit=s, rank=r) not in excluded
    ]


def draw_random_cards(deck: list[Card], count: int) -> list[Card]:
    """Extrae 'count' cartas aleatorias sin reemplazo de la baraja dada."""
    return random.sample(deck, count)