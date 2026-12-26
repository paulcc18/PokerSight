import matplotlib.pyplot as plt
import numpy as np


def plot_montecarlo_vs_dataset(
    base_data: dict,
    mc_data: dict,
    save_path: str | None = None,
) -> None:
    """Compara en un gráfico de barras las frecuencias reales vs. Montecarlo."""
    labels = [f"{k}: {base_data['frecuencias'][k]['nombre'].split(' (')[0]}" for k in map(str, range(10))]
    real_pcts = [base_data["frecuencias"][str(k)]["porcentaje"] for k in range(10)]
    mc_pcts = [mc_data["frecuencias"][str(k)]["porcentaje"] for k in range(10)]

    x = np.arange(len(labels))
    width = 0.38

    fig, ax = plt.subplots(figsize=(12, 6))
    bars1 = ax.bar(x - width / 2, real_pcts, width, label="Dataset Kaggle (1M manos)", color="#2b5c8f")
    bars2 = ax.bar(x + width / 2, mc_pcts, width, label=f"Montecarlo ({mc_data['n_simulaciones']:,} sim.)", color="#e07a5f")

    ax.set_ylabel("Probabilidad (%)")
    ax.set_title("PokerSight: Frecuencias Reales (Kaggle) vs. Simulación de Montecarlo")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=30, ha="right", fontsize=9)
    ax.legend()
    ax.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()


def plot_interpolation_convergence(
    conv_data: dict,
    real_reference: float,
    hand_name: str = "Un Par",
    save_path: str | None = None,
) -> None:
    """Grafica la convergencia de Montecarlo y la curva suavizada por Interpolación."""
    fig, ax = plt.subplots(figsize=(10, 5))

    ax.scatter(
        conv_data["x_points"],
        conv_data["y_points"],
        color="#d62828",
        s=60,
        zorder=5,
        label="Puntos discretos (Montecarlo)",
    )
    ax.plot(
        conv_data["x_dense"],
        conv_data["y_spline"],
        color="#1d3557",
        linewidth=2,
        label="Interpolación (Spline Cúbico)",
    )
    ax.axhline(
        y=real_reference,
        color="#2a9d8f",
        linestyle="--",
        linewidth=1.5,
        label=f"Valor real Kaggle ({real_reference:.2f}%)",
    )

    ax.set_xlabel("Número de simulaciones (N)")
    ax.set_ylabel(f"Probabilidad de '{hand_name}' (%)")
    ax.set_title(f"Convergencia de Montecarlo e Interpolación — {hand_name}")
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()