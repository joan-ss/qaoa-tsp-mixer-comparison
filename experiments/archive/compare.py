"""Comparacio ideal XY vs Row-Swap amb el mateix protocol COBYLA.

Compara configuracions completes amb estats inicials diferents. No mesura
portes ni avantatge quantic. Sense graella ni angles ajustats previament.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

import argparse
import json
from math import isclose, pi
from pathlib import Path
from random import Random

from scipy.optimize import minimize

import row_swap
import xy
from cost import build_cost_hamiltonian
from tsp import distance_matrix, encode_route, exact_tsp, generate_instance, is_valid


def metrics(state, energies, valid, optimal, optimum):
    probabilities = [abs(a)**2 for a in state]
    assert isclose(sum(probabilities), 1, abs_tol=1e-10)
    p_valid = sum(probabilities[i] for i in valid)
    conditional = (sum(probabilities[i] * energies[i] for i in valid) / p_valid
                   if p_valid > 1e-14 else None)
    return {
        "energy": sum(p * e for p, e in zip(probabilities, energies)),
        "p_valid": p_valid,
        "p_opt": sum(probabilities[i] for i in optimal),
        "valid_cost": conditional,
        "valid_relative_gap": conditional / optimum - 1 if conditional is not None else None,
    }


def optimize(module, n, layers, energies, starts, maxeval, tol, valid, optimal, optimum):
    initial = module.initial_state(n)
    best_state = initial
    best_angles = [0.0] * (2 * layers)
    best_energy = sum(abs(a)**2 * e for a, e in zip(initial, energies))
    runs = []
    for start in starts:
        evaluations = 0

        def objective(angles):
            nonlocal evaluations, best_energy, best_state, best_angles
            candidate = initial
            for k in range(layers):
                candidate = module.qaoa_layer(candidate, energies, n, *angles[2*k:2*k+2])
            probabilities = [abs(a)**2 for a in candidate]
            assert isclose(sum(probabilities), 1, abs_tol=1e-10)
            size, mask = n - 1, (1 << (n - 1)) - 1
            assert all(all(((i >> (r * size)) & mask).bit_count() == 1
                           for r in range(size))
                       for i, p in enumerate(probabilities) if p > 1e-12)
            if module is row_swap:
                assert isclose(sum(probabilities[i] for i in valid), 1, abs_tol=1e-10)
            energy = sum(p * e for p, e in zip(probabilities, energies))
            evaluations += 1
            if all(0 <= a <= 2*pi for a in angles) and energy < best_energy:
                best_energy, best_state = energy, candidate
                best_angles = [float(a) for a in angles]
            return energy

        result = minimize(objective, start, method="COBYLA",
                          bounds=[(0, 2*pi)] * len(start),
                          options={"maxiter": maxeval, "rhobeg": 0.1, "tol": tol})
        assert evaluations == result.nfev and evaluations <= maxeval
        runs.append({"start": start, "final_angles": result.x.tolist(),
                     "final_energy": float(result.fun), "evaluations": evaluations,
                     "converged": bool(result.success), "message": str(result.message)})
    final = metrics(best_state, energies, valid, optimal, optimum)
    assert final["energy"] <= best_energy + 1e-10
    return {"initial": metrics(initial, energies, valid, optimal, optimum),
            "best": final, "angles": best_angles,
            "evaluations": sum(r["evaluations"] for r in runs),
            "converged_runs": sum(r["converged"] for r in runs), "runs": runs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=int, nargs="+", default=[11, 22, 33])
    parser.add_argument("--starts", type=int, default=4)
    parser.add_argument("--maxeval", type=int, default=300)
    parser.add_argument("--tol", type=float, default=1e-6)
    parser.add_argument("--optimizer-seed", type=int, default=11)
    parser.add_argument("--output", default="comparison_results.json")
    args = parser.parse_args()
    if args.starts < 1 or args.maxeval < 6 or args.tol <= 0:
        parser.error("Cal starts >= 1, maxeval >= 6 i tol > 0")
    n = 4
    # Els mateixos inicis per als dos mescladors i totes les instancies.
    starts = {}
    for layers in (1, 2):
        rng = Random(args.optimizer_seed + layers)
        starts[layers] = [[rng.uniform(0, 2*pi) for _ in range(2*layers)]
                          for _ in range(args.starts)]
    report = {"protocol": vars(args), "n": n, "layers": [1, 2],
              "angle_bounds": [0, 2*pi], "rhobeg": 0.1,
              "max_evaluations_per_configuration": args.starts * args.maxeval,
              "note": "Different initial states; ideal statevectors; no gate-resource comparison.",
              "results": []}
    print("seed p mixer      E          P(valid) P(opt)   C(valid)   eval  convergit")
    for seed in args.seeds:
        distances = distance_matrix(generate_instance(n, seed))
        energies = build_cost_hamiltonian(distances)
        optimum, routes = exact_tsp(distances)
        optimal = [int(encode_route(route), 2) for route in routes]
        valid = [i for i in range(len(energies)) if is_valid(f"{i:09b}", n)]
        for layers in (1, 2):
            for name, module in (("XY", xy), ("Row-Swap", row_swap)):
                result = optimize(module, n, layers, energies, starts[layers],
                                  args.maxeval, args.tol, valid, optimal, optimum)
                result.update({"seed": seed, "layers": layers, "mixer": name,
                               "optimum": optimum})
                report["results"].append(result)
                m = result["best"]
                cost = f"{m['valid_cost']:.6f}" if m["valid_cost"] is not None else "N/A"
                print(f"{seed:4} {layers} {name:8} {m['energy']:.6f} "
                      f"{m['p_valid']:8.2%} {m['p_opt']:7.2%} {cost:>10} "
                      f"{result['evaluations']:5} {result['converged_runs']}/{args.starts}", flush=True)
    Path(args.output).write_text(json.dumps(report, indent=2, allow_nan=False), encoding="utf-8")
    print(f"Resultats i detall de cada cerca: {args.output}")
    print("C(valid): cost mitja condicionat a ruta valida; E inclou penalitzacions.")
    print("Mateix pressupost maxim; el consum real varia quan COBYLA convergeix abans.")


if __name__ == "__main__":
    main()

