"""Comparacio d'una i dues capes QAOA amb un mixer XY per files."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from cmath import exp
from itertools import combinations, product
from math import cos, isclose, pi, sin, sqrt

from scipy.optimize import minimize

from cost import build_cost_hamiltonian
from tsp import distance_matrix, encode_route, exact_tsp, generate_instance, is_valid


def initial_state(n):
    """Producte d'estats W: un 1 per ciutat, uniforme sobre les posicions."""
    size = n - 1
    state = [0j] * (1 << (size**2))
    amplitude = 1 / sqrt(size**size)
    for positions in product(range(size), repeat=size):
        index = sum(
            1 << (size**2 - 1 - (city * size + position))
            for city, position in enumerate(positions)
        )
        state[index] = amplitude
    return state


def apply_xy(state, n, beta):
    """Aplica rotacions XY per parelles de posicions dins de cada fila."""
    size = n - 1
    result = state.copy()
    stay, exchange = cos(beta), -1j * sin(beta)
    for city in range(size):
        for left, right in combinations(range(size), 2):
            left_mask = 1 << (size**2 - 1 - (city * size + left))
            right_mask = 1 << (size**2 - 1 - (city * size + right))
            for index in range(len(result)):
                if index & left_mask and not index & right_mask:
                    partner = index ^ left_mask ^ right_mask
                    a, b = result[index], result[partner]
                    result[index] = stay * a + exchange * b
                    result[partner] = exchange * a + stay * b
    return result


def qaoa_layer(state, energies, n, gamma, beta):
    phased = [a * exp(-1j * gamma * energy) for a, energy in zip(state, energies)]
    return apply_xy(phased, n, beta)


def main():
    n = 4
    qubits = (n - 1)**2
    distances = distance_matrix(generate_instance(n, seed=11))
    energies = build_cost_hamiltonian(distances)
    state = initial_state(n)
    _, optimal_routes = exact_tsp(distances)
    optimal = [int(encode_route(route), 2) for route in optimal_routes]
    valid = [i for i in range(len(state)) if is_valid(f"{i:0{qubits}b}", n)]
    row_sector = {
        i for i in range(len(state))
        if all((i >> (row * (n - 1)) & 0b111).bit_count() == 1 for row in range(n - 1))
    }

    assert {i for i, a in enumerate(state) if a} == row_sector
    assert apply_xy(state, n, 0) == state
    baseline = sum(abs(a)**2 * energy for a, energy in zip(state, energies))
    best_energy = baseline
    best_state = state
    best_gamma, best_beta = 0.0, 0.0

    evaluations = 0

    def objective(angles):
        # Cada prova torna a partir del mateix estat inicial.
        nonlocal best_energy, best_state, best_gamma, best_beta, evaluations
        gamma, beta = angles
        candidate = qaoa_layer(state, energies, n, gamma, beta)
        probabilities = [abs(a)**2 for a in candidate]
        assert isclose(sum(probabilities), 1, abs_tol=1e-12)
        assert all(i in row_sector for i, p in enumerate(probabilities) if p > 1e-12)
        energy = sum(p * e for p, e in zip(probabilities, energies))
        evaluations += 1
        if all(0 <= angle <= 2 * pi for angle in angles) and energy < best_energy - 1e-12:
            best_energy, best_state = energy, candidate
            best_gamma, best_beta = gamma, beta
        return energy

    # Primer localitzem els millors angles de la graella.
    for g, b in product(range(21), repeat=2):
        objective((g * pi / 10, b * pi / 10))
    grid_evaluations = evaluations
    grid_energy, grid_state = best_energy, best_state
    start = (best_gamma, best_beta)
    print(f"Graella: gamma={start[0]:.4f}, beta={start[1]:.4f}")

    # COBYLA afina aquesta solucio; objective conserva sempre la millor prova.
    # Conservem la finestra [0, 2*pi] de la graella; no implica periodicitat de gamma.
    result = minimize(
        objective, start, method="COBYLA",
        bounds=[(0, 2 * pi), (0, 2 * pi)],
        options={"maxiter": 150, "rhobeg": 0.1, "tol": 1e-6},
    )
    print(f"COBYLA: convergit={result.success}, avaluacions={result.nfev}")
    if not result.success:
        print(f"  {result.message}")

    assert best_energy <= grid_energy + 1e-12
    print(f"Avaluacions: graella={grid_evaluations}, "
          f"COBYLA={evaluations - grid_evaluations}, total={evaluations}")
    print(f"gamma={best_gamma:.4f}, beta={best_beta:.4f}")
    one_energy, one_state = best_energy, best_state
    best_angles = (best_gamma, best_beta, 0.0, 0.0)
    two_evaluations = 0

    # Amb la segona capa a zero reproduim exactament el resultat de p=1.
    assert qaoa_layer(one_state, energies, n, 0.0, 0.0) == one_state

    def objective_two(angles):
        nonlocal best_energy, best_state, best_angles, two_evaluations
        gamma1, beta1, gamma2, beta2 = angles
        first = qaoa_layer(state, energies, n, gamma1, beta1)
        candidate = qaoa_layer(first, energies, n, gamma2, beta2)
        probabilities = [abs(a)**2 for a in candidate]
        assert isclose(sum(probabilities), 1, abs_tol=1e-12)
        assert all(i in row_sector for i, p in enumerate(probabilities) if p > 1e-12)
        energy = sum(p * e for p, e in zip(probabilities, energies))
        two_evaluations += 1
        if all(0 <= angle <= 2 * pi for angle in angles) and energy < best_energy - 1e-12:
            best_energy, best_state = energy, candidate
            best_angles = tuple(angles)
        return energy

    result_two = minimize(
        objective_two, best_angles, method="COBYLA",
        bounds=[(0, 2 * pi)] * 4,
        options={"maxiter": 300, "rhobeg": 0.1, "tol": 1e-6},
    )
    assert best_energy <= one_energy + 1e-12
    print(f"COBYLA p=2: convergit={result_two.success}, avaluacions={two_evaluations}")
    if not result_two.success:
        print(f"  {result_two.message}")
    print("Angles p=2: " + ", ".join(
        f"{name}={value:.6f}"
        for name, value in zip(("gamma1", "beta1", "gamma2", "beta2"), best_angles)
    ))
    print(f"Avaluacions totals (graella + p=1 + p=2): {evaluations + two_evaluations}")
    for name, vector, energy in (("Inicial", state, baseline),
                                ("Graella", grid_state, grid_energy),
                                ("QAOA p=1", one_state, one_energy),
                                ("QAOA p=2", best_state, best_energy)):
        p_valid = sum(abs(vector[i])**2 for i in valid)
        p_opt = sum(abs(vector[i])**2 for i in optimal)
        print(f"{name}: E={energy:.6f}, P(valid)={p_valid:.4%}, P(opt)={p_opt:.4%}")


if __name__ == "__main__":
    main()
