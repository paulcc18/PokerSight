import numpy as np
from scipy.interpolate import CubicSpline, lagrange


def interpolate_lagrange(x_points: list[float], y_points: list[float], x_eval: np.ndarray) -> np.ndarray:
    """
    Construye el polinomio interpolador de Lagrange a partir de puntos discretos
    y lo evalúa en el arreglo continuo 'x_eval'.
    """
    if len(x_points) != len(y_points):
        raise ValueError("x_points e y_points deben tener la misma longitud.")
    poly = lagrange(x_points, y_points)
    return poly(x_eval)


def interpolate_cubic_spline(
    x_points: list[float],
    y_points: list[float],
    x_eval: np.ndarray,
) -> np.ndarray:
    """
    Ajusta un Spline Cúbico natural sobre los puntos discretos (ordenados por X)
    para obtener una curva suave que estime valores intermedios.
    """
    if len(x_points) != len(y_points):
        raise ValueError("x_points e y_points deben tener la misma longitud.")
    if len(x_points) < 3:
        raise ValueError("Se necesitan al menos 3 puntos para un Spline Cúbico.")

    # Asegurar orden ascendente en X
    order = np.argsort(x_points)
    x_sorted = np.array(x_points)[order]
    y_sorted = np.array(y_points)[order]

    cs = CubicSpline(x_sorted, y_sorted, bc_type="natural")
    return cs(x_eval)


def compute_convergence_curve(
    sim_func,
    sample_sizes: list[int],
    target_class: str = "1",
) -> dict:
    """
    Ejecuta 'sim_func' en cada tamaño de muestra en 'sample_sizes' y devuelve
    los puntos discretos junto con la curva interpolada (Spline Cúbico y Lagrange).
    """
    y_values = []
    for n in sample_sizes:
        res = sim_func(n_simulations=n)
        y_values.append(res["frecuencias"][target_class]["porcentaje"])

    x_dense = np.linspace(min(sample_sizes), max(sample_sizes), 200)
    y_spline = interpolate_cubic_spline(sample_sizes, y_values, x_dense)
    y_lagrange = interpolate_lagrange(sample_sizes, y_values, x_dense)

    return {
        "x_points": sample_sizes,
        "y_points": y_values,
        "x_dense": x_dense,
        "y_spline": y_spline,
        "y_lagrange": y_lagrange,
    }