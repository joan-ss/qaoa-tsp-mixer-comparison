"""Una capa de QAOA amb un mixer XY per files, simulada amb vectors d'estat."""

from cmath import exp
from itertools import combinations, product
from math import cos, isclose, pi, sin, sqrt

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

    # Cerca petita per veure el funcionament d'una capa.
    for g, b in product(range(21), repeat=2):
        gamma, beta = g * pi / 10, b * pi / 10
        candidate = qaoa_layer(state, energies, n, gamma, beta)
        probabilities = [abs(a)**2 for a in candidate]
        assert isclose(sum(probabilities), 1, abs_tol=1e-12)
        assert all(i in row_sector for i, p in enumerate(probabilities) if p > 1e-12)
        energy = sum(p * e for p, e in zip(probabilities, energies))
        if energy < best_energy - 1e-12:
            best_energy, best_state = energy, candidate
            best_gamma, best_beta = gamma, beta

    print(f"gamma={best_gamma:.4f}, beta={best_beta:.4f}")
    for name, vector, energy in (("Inicial", state, baseline), ("QAOA", best_state, best_energy)):
        p_valid = sum(abs(vector[i])**2 for i in valid)
        p_opt = sum(abs(vector[i])**2 for i in optimal)
        print(f"{name}: E={energy:.6f}, P(valid)={p_valid:.4%}, P(opt)={p_opt:.4%}")


if __name__ == "__main__":
    main()
