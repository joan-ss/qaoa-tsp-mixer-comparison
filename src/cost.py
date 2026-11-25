"""Hamiltonia diagonal de cost per al TSP amb la ciutat inicial fixada."""

from math import isclose

from tsp import decode_bitstring, distance_matrix, exact_tsp, generate_instance, is_valid, route_cost


def cost_energy(bits, distances, penalty):
    """Avalua l'energia d'una cadena de bits en l'ordre de tsp.py."""
    size = len(distances) - 1
    if size < 1 or len(bits) != size**2 or set(bits) - {"0", "1"}:
        raise ValueError("Cal una cadena de (n-1)^2 bits.")

    # x[ciutat - 1][posicio - 1]
    x = [list(map(int, bits[start:start + size])) for start in range(0, len(bits), size)]
    cost = sum(
        distances[0][i + 1] * x[i][0] + distances[i + 1][0] * x[i][-1]
        for i in range(size)
    )
    cost += sum(
        distances[i + 1][j + 1] * x[i][t] * x[j][t + 1]
        for t in range(size - 1)
        for i in range(size)
        for j in range(size)
    )
    row_violation = sum((sum(row) - 1)**2 for row in x)
    col_violation = sum((sum(col) - 1)**2 for col in zip(*x))
    return cost + penalty * (row_violation + col_violation)


def build_cost_hamiltonian(distances):
    """Torna la diagonal de H_C, indexada per int(bits, 2)."""
    qubits = (len(distances) - 1)**2
    penalty = 2 * max(map(max, distances))
    return [
        cost_energy(f"{index:0{qubits}b}", distances, penalty)
        for index in range(2**qubits)
    ]


def check_instance(distances):
    n = len(distances)
    qubits = (n - 1)**2
    diagonal = build_cost_hamiltonian(distances)
    best_cost, best_routes = exact_tsp(distances)

    valid_count = 0
    lowest_invalid = float("inf")
    ground_routes = set()
    for index, energy in enumerate(diagonal):
        bits = f"{index:0{qubits}b}"
        if is_valid(bits, n):
            valid_count += 1
            route = decode_bitstring(bits, n)
            assert isclose(energy, route_cost(route, distances), abs_tol=1e-12)
            if isclose(energy, best_cost, abs_tol=1e-12):
                ground_routes.add(route)
        else:
            lowest_invalid = min(lowest_invalid, energy)

    assert valid_count == 6
    assert lowest_invalid > best_cost
    assert ground_routes == set(best_routes)
    return best_cost, lowest_invalid


if __name__ == "__main__":
    square = [(0, 0), (1, 0), (1, 1), (0, 1)]
    instances = [("Quadrat", square)]
    instances += [(f"Llavor {seed}", generate_instance(4, seed)) for seed in (11, 22, 33, 44, 55)]
    for name, coords in instances:
        best, invalid = check_instance(distance_matrix(coords))
        print(f"{name}: minim valid = {best:.8f}, minim invalid = {invalid:.8f}")
