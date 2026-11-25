"""Row-Swap ideal: producte ordenat de exp(-i beta S_ab), S_ab intercanvia files.

Simulacio amb vector d'estat, no una descomposicio en portes de maquinari.
L'estat inicial es uniforme sobre totes les permutacions valides; el seu cost
de preparacio s'haura de comptar en la futura comparacio de recursos.
"""

import argparse
from cmath import exp
from itertools import combinations, permutations
from math import cos, isclose, pi, sin, sqrt
from random import Random

from scipy.optimize import minimize

from cost import build_cost_hamiltonian
from tsp import distance_matrix, encode_route, exact_tsp, generate_instance, is_valid


def initial_state(n):
    """Superposicio uniforme de rutes amb ciutat 0 fixada."""
    routes = [(0,) + order for order in permutations(range(1, n))]
    state = [0j] * (1 << ((n - 1)**2))
    for route in routes:
        state[int(encode_route(route), 2)] = 1 / sqrt(len(routes))
    return state


def swap_rows(index, n, left, right):
    size = n - 1
    mask = (1 << size) - 1
    shift_left, shift_right = (size - 1 - left) * size, (size - 1 - right) * size
    difference = ((index >> shift_left) ^ (index >> shift_right)) & mask
    return index ^ (difference << shift_left) ^ (difference << shift_right)


def apply_row_pair(state, n, beta, left, right):
    """Una rotacio de files senceres; no es un producte de rotacions per qubit."""
    result = state.copy()
    stay, exchange = cos(beta), -1j * sin(beta)
    for index in range(len(state)):
        partner = swap_rows(index, n, left, right)
        if index < partner:
            a, b = state[index], state[partner]
            result[index] = stay * a + exchange * b
            result[partner] = exchange * a + stay * b
        elif index == partner:
            result[index] = exp(-1j * beta) * state[index]
    return result


def apply_row_swap(state, n, beta):
    result = state.copy()
    for left, right in combinations(range(n - 1), 2):
        result = apply_row_pair(result, n, beta, left, right)
    return result


def qaoa_layer(state, energies, n, gamma, beta):
    phased = [a * exp(-1j * gamma * e) for a, e in zip(state, energies)]
    return apply_row_swap(phased, n, beta)


def run_checks():
    n = 4
    state = initial_state(n)
    valid = {i for i in range(len(state)) if is_valid(f"{i:09b}", n)}
    assert {i for i, a in enumerate(state) if a} == valid
    assert apply_row_swap(state, n, 0) == state
    # Totes les transposicions conserven la validesa i son involucions.
    for left, right in combinations(range(n - 1), 2):
        for index in valid:
            partner = swap_rows(index, n, left, right)
            assert partner in valid
            assert swap_rows(partner, n, left, right) == index
        # Verificacio de la inversa amb amplituds complexes no uniformes.
        probe = [complex(i % 7, i % 5) for i in range(len(state))]
        restored = apply_row_pair(apply_row_pair(probe, n, 0.37, left, right),
                                  n, -0.37, left, right)
        assert all(abs(a - b) < 1e-12 for a, b in zip(probe, restored))
        basis = [0j] * len(state)
        index = min(valid)
        basis[index] = 1
        exchanged = apply_row_pair(basis, n, pi / 2, left, right)
        assert abs(exchanged[swap_rows(index, n, left, right)] + 1j) < 1e-12
    energies = build_cost_hamiltonian(distance_matrix(generate_instance(n, 11)))
    for gamma, beta in ((0.3, 0.7), (1.2, 5.9)):
        state = qaoa_layer(state, energies, n, gamma, beta)
        assert isclose(sum(abs(a)**2 for a in state), 1, abs_tol=1e-12)
        assert sum(abs(a)**2 for i, a in enumerate(state) if i not in valid) < 1e-12
    print("Comprovacions Row-Swap superades.")


def main(layers=1, seed=11):
    n = 4
    distances = distance_matrix(generate_instance(n, seed))
    energies = build_cost_hamiltonian(distances)
    state = initial_state(n)
    optimum, routes = exact_tsp(distances)
    optimal = [int(encode_route(route), 2) for route in routes]
    valid = [i for i in range(len(state)) if is_valid(f"{i:09b}", n)]
    baseline = sum(abs(a)**2 * e for a, e in zip(state, energies))
    best_energy, best_state, best_angles = baseline, state, (0.0,) * (2 * layers)
    evaluations = 0

    def objective(angles):
        nonlocal best_energy, best_state, best_angles, evaluations
        candidate = state
        for k in range(layers):
            candidate = qaoa_layer(candidate, energies, n, *angles[2*k:2*k+2])
        probabilities = [abs(a)**2 for a in candidate]
        assert isclose(sum(probabilities), 1, abs_tol=1e-12)
        assert isclose(sum(probabilities[i] for i in valid), 1, abs_tol=1e-12)
        energy = sum(p * e for p, e in zip(probabilities, energies))
        evaluations += 1
        if all(0 <= a <= 2*pi for a in angles) and energy < best_energy:
            best_energy, best_state, best_angles = energy, candidate, tuple(angles)
        return energy

    rng = Random(11)
    for run in range(4):
        start = [rng.uniform(0, 2*pi) for _ in range(2 * layers)]
        result = minimize(objective, start, method="COBYLA", bounds=[(0, 2*pi)] * len(start),
                          options={"maxiter": 300, "rhobeg": 0.1, "tol": 1e-6})
        print(f"Inici {run+1}: E_final={result.fun:.6f}, avaluacions={result.nfev}, "
              f"convergit={result.success}")
    print(f"Row-Swap p={layers}, optim exacte={optimum:.6f}, avaluacions={evaluations}")
    print(f"Angles (gamma1, beta1, ...): {best_angles}")
    for name, vector, energy in (("Inicial", state, baseline), ("QAOA", best_state, best_energy)):
        print(f"{name}: E={energy:.6f}, "
              f"P(valid)={sum(abs(vector[i])**2 for i in valid):.4%}, "
              f"P(opt)={sum(abs(vector[i])**2 for i in optimal):.4%}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--layers", type=int, choices=(1, 2), default=1)
    parser.add_argument("--seed", type=int, default=11)
    args = parser.parse_args()
    if args.check:
        run_checks()
    else:
        main(args.layers, args.seed)
