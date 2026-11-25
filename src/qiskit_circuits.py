"""Circuits Qiskit equivalents al simulador ideal, i recursos preliminars.

Row-Swap usa un qubit auxiliar net i intercanvis de files controlats.
La preparacio uniforme de permutacions usa sintesi generica: aquests costos
no son una implementacio optimitzada ni una comparacio final de mixers.
"""

import sys
from pathlib import Path

# Instal.lacio local opcional; no modifica l'entorn Anaconda.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".qiskit_deps"))

import json
from itertools import combinations

import numpy as np
import qiskit
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import StatePreparation
from qiskit.quantum_info import Statevector

import xy
import row_swap
from cost import build_cost_hamiltonian
from tsp import distance_matrix, generate_instance


def prepare(n, mixer):
    size = n - 1
    qubits = size**2
    qc = QuantumCircuit(qubits + (mixer == "Row-Swap"))
    if mixer == "XY":
        w = np.zeros(1 << size, dtype=complex)
        for k in range(size):
            w[1 << k] = 1 / np.sqrt(size)
        for city in range(size):
            qc.append(StatePreparation(w), [qubits-1-(city*size+t) for t in range(size)])
    else:
        qc.append(StatePreparation(row_swap.initial_state(n)), range(qubits))
    return qc


def append_cost(qc, energies, gamma, qubits):
    # Reconstruction exacte du QUBO: constante, termes lineaires, quadratiques.
    constant = energies[0]
    linear = [energies[1 << i] - constant for i in range(qubits)]
    qc.global_phase -= gamma * constant
    for i, value in enumerate(linear):
        if abs(value) > 1e-12:
            qc.p(-gamma * value, i)
    for i, j in combinations(range(qubits), 2):
        value = energies[(1 << i) | (1 << j)] - constant - linear[i] - linear[j]
        if abs(value) > 1e-12:
            qc.cp(-gamma * value, i, j)


def append_mixer(qc, n, mixer, beta):
    size, qubits = n - 1, (n - 1)**2
    def wire(city, position):
        return qubits - 1 - (city * size + position)
    if mixer == "XY":
        # exp[-i beta (XX+YY)/2], meme convention que xy.py.
        for city in range(size):
            for left, right in combinations(range(size), 2):
                a, b = wire(city, left), wire(city, right)
                qc.rxx(beta, a, b)
                qc.ryy(beta, a, b)
    else:
        aux = qubits
        # S^2=I: calcul du secteur propre +/-1, phase, puis desintrication.
        for left, right in combinations(range(size), 2):
            qc.h(aux)
            for t in range(size):
                qc.cswap(aux, wire(left, t), wire(right, t))
            qc.h(aux)
            qc.rz(2 * beta, aux)
            qc.h(aux)
            for t in range(size):
                qc.cswap(aux, wire(left, t), wire(right, t))
            qc.h(aux)


def build_circuit(n, energies, mixer, angles):
    qc = prepare(n, mixer)
    for gamma, beta in zip(angles[::2], angles[1::2]):
        append_cost(qc, energies, gamma, (n - 1)**2)
        append_mixer(qc, n, mixer, beta)
    return qc


def resources(qc):
    compiled = transpile(qc, basis_gates=["u", "cx"], optimization_level=1,
                         seed_transpiler=11)
    assert all(item.operation.name in ("u", "cx") for item in compiled.data)
    return {"qubits": compiled.num_qubits, "cx": int(compiled.count_ops().get("cx", 0)),
            "one_qubit": int(compiled.count_ops().get("u", 0)), "depth": compiled.depth()}


def main():
    results_dir = Path(__file__).resolve().parents[1] / "results"
    results_dir.mkdir(exist_ok=True)
    n = 4
    checks, rows = [], []
    for seed in (11, 22):
        energies = build_cost_hamiltonian(distance_matrix(generate_instance(n, seed)))
        # Valida el cost sobre totes les cadenes, incloses les invalides.
        cost = QuantumCircuit(9)
        for q in range(9):
            cost.h(q)
        append_cost(cost, energies, 0.37, 9)
        expected = np.exp(-1j * 0.37 * np.array(energies)) / np.sqrt(512)
        assert np.allclose(Statevector.from_instruction(cost).data, expected, atol=1e-9)
        for mixer, module in (("XY", xy), ("Row-Swap", row_swap)):
            for angles in ((0.37, 0.61), (0.27, 0.83, 0.59, 1.17)):
                qc = build_circuit(n, energies, mixer, angles)
                reference = module.initial_state(n)
                for gamma, beta in zip(angles[::2], angles[1::2]):
                    reference = module.qaoa_layer(reference, energies, n, gamma, beta)
                actual = Statevector.from_instruction(qc).data
                if mixer == "Row-Swap":
                    reference = np.concatenate([reference, np.zeros(512)])
                overlap = abs(np.vdot(reference, actual))**2
                assert abs(overlap - 1) < 1e-9, (seed, mixer, angles, overlap)
                checks.append({"seed": seed, "mixer": mixer, "layers": len(angles)//2,
                               "fidelity": float(overlap)})
                if seed == 11:
                    prep = prepare(n, mixer)
                    layers = QuantumCircuit(qc.num_qubits)
                    for gamma, beta in zip(angles[::2], angles[1::2]):
                        append_cost(layers, energies, gamma, 9)
                        append_mixer(layers, n, mixer, beta)
                    rows.append({"mixer": mixer, "layers": len(angles)//2,
                                 "preparation": resources(prep),
                                 "layers_only": resources(layers), "total": resources(qc)})
    report = {"qiskit_version": qiskit.__version__, "checks": checks, "resources": rows,
              "conditions": "n=4; generic nonzero angles; u/cx; all-to-all; optimization_level=1; transpiler seed=11",
              "limitations": "Generic permutation state preparation, not optimized; no noise or routing; preliminary costs only."}
    (results_dir / "qiskit_validation.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    text = ["# Validacio dels circuits Qiskit", "",
            f"Qiskit {qiskit.__version__}. {len(checks)} circuits validats contra el simulador propi (fidelitat > 1 - 1e-9).",
            "Cost validat tambe sobre les 512 cadenes de dues instancies.", "",
            "| Mesclador | Capes | Qubits | CX preparacio | CX capes | CX total | Profunditat total |",
            "|---|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        text.append(f"| {r['mixer']} | {r['layers']} | {r['total']['qubits']} | "
                    f"{r['preparation']['cx']} | {r['layers_only']['cx']} | "
                    f"{r['total']['cx']} | {r['total']['depth']} |")
    text += ["", "Els totals es compilen conjuntament; poden diferir de sumar components.",
             "Mateixa base u/CX, connectivitat completa, optimitzacio 1, angles generics no nuls.",
             "Row-Swap inclou un auxiliar que torna a zero. Preparacio de permutacions sintetitzada genericament.",
             "Aquests costos son preliminars: no demostren quin mixer es millor amb preparacions optimitzades o maquinari real."]
    (results_dir / "qiskit_validation.md").write_text("\n".join(text), encoding="utf-8")
    print("\n".join(text))


if __name__ == "__main__":
    main()
