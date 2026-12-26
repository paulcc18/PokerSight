# PokerSight 🃏📊

> *Ya no es cuestión de adivinar por suerte, sino de decidir con datos.*

Sistema de simulación y predicción de probabilidades para manos de Póker mediante el **método de Montecarlo** e **Interpolación Numérica**, validado con el dataset histórico *UCI Poker Hand* (Kaggle).

## Estructura del proyecto
- `data/`: Dataset crudo de Kaggle (`raw/`) y frecuencias procesadas (`processed/`).
- `src/data/`: Lectura y limpieza del dataset histórico.
- `src/poker/`: Representación de cartas, baraja y evaluador de jugadas (0 a 9).
- `src/math_engine/`: Motor de simulación Montecarlo e Interpolación Numérica.
- `src/ui/`: Generación de gráficas comparativas y métricas.

## Instalación rápida
1. Clonar el repositorio:
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd pokersight