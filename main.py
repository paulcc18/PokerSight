import json
from pathlib import Path

from src.data.loader import PROCESSED_JSON_PATH, generate_base_frequencies
from src.math_engine.interpolation import compute_convergence_curve
from src.math_engine.montecarlo import (
    estimate_completion_odds,
    simulate_hand_probabilities,
)
from src.poker.cards import Card
from src.ui.visualizer import (
    plot_interpolation_convergence,
    plot_montecarlo_vs_dataset,
)


def load_base_frequencies() -> dict:
    if not PROCESSED_JSON_PATH.exists():
        print("Generando frecuencias base desde el dataset de Kaggle...")
        return generate_base_frequencies()
    with open(PROCESSED_JSON_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def main() -> None:
    print("=" * 60)
    print("  PokerSight — Montecarlo + Interpolación Numérica")
    print("=" * 60)

    # 1. Cargar frecuencias reales del dataset
    base_data = load_base_frequencies()
    print(f"\n[1] Base de datos cargada: {base_data['total_manos']:,} manos reales.")

    # 2. Simulación general de Montecarlo
    n_sims = 20_000
    print(f"\n[2] Ejecutando simulación de Montecarlo ({n_sims:,} manos)...")
    mc_data = simulate_hand_probabilities(n_simulations=n_sims)

    print(f"{'Jugada':<26} | {'Kaggle (%)':>10} | {'Montecarlo (%)':>14}")
    print("-" * 58)
    for k in range(10):
        key = str(k)
        nombre = base_data["frecuencias"][key]["nombre"].split(" (")[0]
        real_pct = base_data["frecuencias"][key]["porcentaje"]
        mc_pct = mc_data["frecuencias"][key]["porcentaje"]
        print(f"{k}. {nombre:<23} | {real_pct:>10.4f} | {mc_pct:>14.4f}")

    # 3. Simulación de una mano parcial en vivo
    mano_ejemplo = [Card(1, 1), Card(2, 1), Card(1, 13)]  # A♥, A♠, K♥
    print(f"\n[3] Análisis en vivo para mano parcial: {[str(c) for c in mano_ejemplo]}")
    live_odds = estimate_completion_odds(mano_ejemplo, n_simulations=10_000)
    print(f"    Probabilidad de terminar con Par o mejor: {live_odds['prob_mejor_que_carta_alta']}%")
    for k in range(1, 10):
        info = live_odds["frecuencias"][str(k)]
        if info["conteo"] > 0:
            print(f"      - {info['nombre']}: {info['porcentaje']:.2f}%")

    # 4. Curva de convergencia e Interpolación (para 'Un Par' = clase '1')
    print("\n[4] Calculando curva de convergencia con Interpolación (Spline Cúbico)...")
    sample_sizes = [200, 500, 1000, 2500, 5000, 10000]
    conv_data = compute_convergence_curve(
        sim_func=simulate_hand_probabilities,
        sample_sizes=sample_sizes,
        target_class="1",
    )
    real_one_pair = base_data["frecuencias"]["1"]["porcentaje"]

    # 5. Mostrar gráficas
    print("\n[5] Abriendo gráficas comparativas...")
    plot_montecarlo_vs_dataset(base_data, mc_data)
    plot_interpolation_convergence(conv_data, real_reference=real_one_pair, hand_name="Un Par")


if __name__ == "__main__":
    main()