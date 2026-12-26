import json
from pathlib import Path
import pandas as pd

# Nombres de columnas según poker-hand.names
COLUMNS = [
    "S1", "C1",
    "S2", "C2",
    "S3", "C3",
    "S4", "C4",
    "S5", "C5",
    "CLASS",
]

# Diccionario para traducir la columna CLASS (0 a 9)
HAND_NAMES = {
    0: "Carta Alta (Nothing)",
    1: "Un Par (One pair)",
    2: "Doble Par (Two pairs)",
    3: "Trío (Three of a kind)",
    4: "Escalera (Straight)",
    5: "Color (Flush)",
    6: "Full House",
    7: "Póker (Four of a kind)",
    8: "Escalera de Color (Straight flush)",
    9: "Escalera Real (Royal flush)",
}

RAW_DATA_PATH = Path("data/raw/poker-hand-testing.data")
PROCESSED_JSON_PATH = Path("data/processed/frecuencias_base.json")


def load_poker_dataset(filepath: Path = RAW_DATA_PATH, nrows: int | None = None) -> pd.DataFrame:
    """Carga el dataset UCI Poker Hand (.data) en un DataFrame."""
    if not filepath.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo {filepath}. Colócalo dentro de data/raw/."
        )
    return pd.read_csv(filepath, header=None, names=COLUMNS, nrows=nrows)


def generate_base_frequencies(
    input_path: Path = RAW_DATA_PATH,
    output_path: Path = PROCESSED_JSON_PATH,
) -> dict:
    """Calcula las frecuencias y probabilidades reales y las guarda en JSON."""
    df = load_poker_dataset(input_path)
    total_hands = len(df)
    counts = df["CLASS"].value_counts().sort_index()

    summary = {
        "total_manos": int(total_hands),
        "archivo_fuente": input_path.name,
        "frecuencias": {},
    }

    for hand_class in range(10):
        count = int(counts.get(hand_class, 0))
        prob = count / total_hands if total_hands > 0 else 0.0
        summary["frecuencias"][str(hand_class)] = {
            "nombre": HAND_NAMES[hand_class],
            "conteo": count,
            "probabilidad": round(prob, 8),
            "porcentaje": round(prob * 100, 6),
        }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    return summary


if __name__ == "__main__":
    print("Procesando 1,000,000 de manos reales...")
    resultado = generate_base_frequencies()
    print(f"Resumen guardado en: {PROCESSED_JSON_PATH}")
    for k, v in resultado["frecuencias"].items():
        print(f"  [{k}] {v['nombre']}: {v['conteo']:,} ({v['porcentaje']}%)")