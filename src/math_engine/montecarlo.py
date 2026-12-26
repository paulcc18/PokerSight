from collections import Counter
from src.poker.cards import Card, create_deck, draw_random_cards
from src.poker.evaluator import HAND_NAMES, evaluate_hand


def simulate_hand_probabilities(n_simulations: int = 10_000) -> dict:
    """
    Simula 'n_simulations' manos aleatorias de 5 cartas desde un mazo completo
    y calcula las frecuencias y porcentajes de cada jugada (0 a 9).
    """
    if n_simulations <= 0:
        raise ValueError("n_simulations debe ser mayor que 0.")

    deck = create_deck()
    counts = Counter()

    for _ in range(n_simulations):
        hand = draw_random_cards(deck, 5)
        hand_class = evaluate_hand(hand)
        counts[hand_class] += 1

    resultados = {}
    for hand_class in range(10):
        c = counts.get(hand_class, 0)
        prob = c / n_simulations
        resultados[str(hand_class)] = {
            "nombre": HAND_NAMES[hand_class],
            "conteo": c,
            "probabilidad": round(prob, 8),
            "porcentaje": round(prob * 100, 6),
        }

    return {
        "n_simulaciones": n_simulations,
        "frecuencias": resultados,
    }


def estimate_completion_odds(
    known_cards: list[Card],
    n_simulations: int = 10_000,
) -> dict:
    """
    Dadas entre 1 y 4 cartas conocidas, simula miles de repartos aleatorios
    con las cartas restantes del mazo para estimar la probabilidad de formar
    cada jugada de 5 cartas.
    """
    if not (1 <= len(known_cards) <= 4):
        raise ValueError("Debes proporcionar entre 1 y 4 cartas conocidas.")
    if n_simulations <= 0:
        raise ValueError("n_simulations debe ser mayor que 0.")

    remaining_deck = create_deck(excluded_cards=known_cards)
    cards_needed = 5 - len(known_cards)
    counts = Counter()

    for _ in range(n_simulations):
        drawn = draw_random_cards(remaining_deck, cards_needed)
        full_hand = known_cards + drawn
        hand_class = evaluate_hand(full_hand)
        counts[hand_class] += 1

    resultados = {}
    for hand_class in range(10):
        c = counts.get(hand_class, 0)
        prob = c / n_simulations
        resultados[str(hand_class)] = {
            "nombre": HAND_NAMES[hand_class],
            "conteo": c,
            "probabilidad": round(prob, 8),
            "porcentaje": round(prob * 100, 6),
        }

    prob_par_o_mejor = sum(
        resultados[str(k)]["probabilidad"] for k in range(1, 10)
    )

    return {
        "cartas_conocidas": [str(c) for c in known_cards],
        "n_simulaciones": n_simulations,
        "prob_mejor_que_carta_alta": round(prob_par_o_mejor * 100, 4),
        "frecuencias": resultados,
    }