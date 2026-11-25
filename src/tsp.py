"""Base clásica del experimento XY vs. Row-Swap para el TSP."""

import argparse
from itertools import permutations
from math import dist, isclose
from random import Random


def generate_instance(n, seed):
    rng = Random(seed)
    return [(rng.random(), rng.random()) for _ in range(n)]


def distance_matrix(coords):
    return [[dist(a, b) for b in coords] for a in coords]


def route_cost(route, distances):
    """La ruta incluye el 0 inicial. El retorno al 0 se suma aquí."""
    return sum(distances[a][b] for a, b in zip(route, route[1:] + route[:1]))


def exact_tsp(distances):
    """Devuelve la longitud mínima y todos los tours óptimos."""
    candidates = []
    for order in permutations(range(1, len(distances))):
        route = (0,) + order
        candidates.append((route_cost(route, distances), route))
    best_cost = min(cost for cost, _ in candidates)
    optimal_routes = [
        route for cost, route in candidates
        if isclose(cost, best_cost, rel_tol=1e-12, abs_tol=1e-12)
    ]
    return best_cost, optimal_routes


def encode_route(route):
    """Filas = ciudades 1..n-1. Columnas = posiciones 1..n-1."""
    n = len(route)
    if n < 2 or route[0] != 0 or set(route) != set(range(n)):
        raise ValueError("La ruta debe empezar en 0 y visitar cada ciudad una vez.")
    return "".join(
        "1" if route[position] == city else "0"
        for city in range(1, n)
        for position in range(1, n)
    )


def decode_bitstring(bits, n):
    """Lee la matriz por filas y recupera la ruta si es válida."""
    size = n - 1
    if size < 1 or len(bits) != size**2 or set(bits) - {"0", "1"}:
        raise ValueError("Se esperan (n-1)^2 caracteres binarios.")
    rows = [bits[start:start + size] for start in range(0, len(bits), size)]
    columns = list(zip(*rows))
    if any(row.count("1") != 1 for row in rows + columns):
        raise ValueError("Cada ciudad y cada posición deben aparecer una vez.")
    return (0,) + tuple(column.index("1") + 1 for column in columns)


def is_valid(bits, n):
    try:
        decode_bitstring(bits, n)
    except ValueError:
        return False
    return True


def plot_route(coords, route, cost, output=None):
    """Muestra las ciudades y el ciclo completo de una ruta del TSP."""
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise RuntimeError(
            "La visualización necesita matplotlib: pip install matplotlib"
        ) from exc

    fig, ax = plt.subplots(figsize=(7, 6))
    for step, (a, b) in enumerate(zip(route, route[1:] + route[:1]), start=1):
        x1, y1 = coords[a]
        x2, y2 = coords[b]
        ax.annotate(
            "", xy=(x2, y2), xytext=(x1, y1),
            arrowprops=dict(arrowstyle="->", color="tab:blue", lw=2),
            zorder=1,
        )
        ax.text(
            (x1 + x2) / 2, (y1 + y2) / 2, str(step),
            color="tab:blue", fontsize=9,
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.8),
        )

    xs, ys = zip(*coords)
    ax.scatter(xs, ys, s=120, color="tab:blue", zorder=3, label="Ciudades")
    ax.scatter(*coords[0], s=200, color="tab:orange", zorder=4, label="Inicio y final (0)")
    for city, (x, y) in enumerate(coords):
        ax.annotate(str(city), (x, y), xytext=(8, 8), textcoords="offset points")

    cycle = " → ".join(map(str, route + route[:1]))
    ax.set_title(f"TSP: ruta óptima\n{cycle}\nLongitud total: {cost:.4f}")
    ax.set(xlabel="X", ylabel="Y", aspect="equal")
    ax.margins(0.15)
    ax.grid(alpha=0.2)
    ax.legend()
    fig.tight_layout()
    if output:
        fig.savefig(output, dpi=180)
        plt.close(fig)
    else:
        plt.show()


def run_checks():
    square = [(0, 0), (1, 0), (1, 1), (0, 1)]
    distances = distance_matrix(square)
    assert all(distances[i][i] == 0 for i in range(4))
    assert all(distances[i][j] == distances[j][i] for i in range(4) for j in range(4))

    cost, routes = exact_tsp(distances)
    assert cost == 4
    assert set(routes) == {(0, 1, 2, 3), (0, 3, 2, 1)}
    assert encode_route((0, 2, 1, 3)) == "010100001"

    valid_encodings = set()
    for order in permutations(range(1, 4)):
        route = (0,) + order
        bits = encode_route(route)
        assert decode_bitstring(bits, 4) == route
        valid_encodings.add(bits)
    assert {f"{value:09b}" for value in range(512) if is_valid(f"{value:09b}", 4)} == valid_encodings
    print("Comprobaciones superadas.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=11)
    plot_options = parser.add_mutually_exclusive_group()
    plot_options.add_argument("--plot", dest="plot", action="store_true", help="Muestra la ruta óptima en un gráfico (por defecto).")
    plot_options.add_argument("--no-plot", dest="plot", action="store_false", help="Ejecuta sin abrir el gráfico.")
    parser.set_defaults(plot=True)
    parser.add_argument("--save-plot", metavar="ARCHIVO", help="Guarda el gráfico, por ejemplo ruta.png.")
    parser.add_argument("--check", action="store_true", help="Ejecuta las comprobaciones clásicas.")
    args = parser.parse_args()

    if args.check:
        run_checks()
    else:
        coords = generate_instance(4, args.seed)
        cost, routes = exact_tsp(distance_matrix(coords))
        print(f"Semilla: {args.seed}")
        print(f"Longitud óptima: {cost:.8f}")
        for route in routes:
            cycle = " -> ".join(map(str, route + (0,)))
            print(f"{cycle} | bits: {encode_route(route)}")
        if args.plot or args.save_plot:
            try:
                plot_route(coords, routes[0], cost, output=args.save_plot)
            except RuntimeError as exc:
                parser.exit(1, f"{exc}\n")
