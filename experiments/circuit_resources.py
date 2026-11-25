"""Compile existing optimized QAOA circuits and validate their ideal results."""
import argparse
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent if (HERE.parent / "src").is_dir() else HERE
sys.path.insert(0, str(ROOT / "src" if (ROOT / "src").is_dir() else ROOT))
sys.path.insert(0, str(ROOT / ".qiskit_deps"))

import qiskit_circuits as circuits
import numpy as np
import qiskit
from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector
from cost import build_cost_hamiltonian
from tsp import generate_instance, distance_matrix, exact_tsp, encode_route, is_valid
import xy
import row_swap


def compile_circuit(qc):
    # Same conditions as the preliminary qiskit_validation experiment.
    result = transpile(qc, basis_gates=["u", "cx"], optimization_level=1, seed_transpiler=11)
    assert all(item.operation.name in ("u", "cx") for item in result.data)
    return result


def counts(qc):
    return dict(qubits=qc.num_qubits, cx=int(qc.count_ops().get("cx", 0)),
                one_qubit=int(qc.count_ops().get("u", 0)), depth=qc.depth())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, default=Path("results/circuit_resources.json"))
    parser.add_argument("--resume", action="store_true", help="Reutilitza circuits ja validats amb els mateixos angles i protocol")
    args = parser.parse_args()
    report = json.loads(args.input.read_text(encoding="utf-8"))
    n = report["n"]
    assert n == 4
    output = {"n": n, "source": str(args.input), "optimizer_protocol": report["protocol"],
              "compilation": {"qiskit": qiskit.__version__, "numpy": np.__version__,
                              "basis_gates": ["u", "cx"], "optimization_level": 1,
                              "seed_transpiler": 11, "connectivity": "all-to-all, no routing",
                              "measurement_gates": False},
              "limitations": "Generic preparation; different initial states; per final circuit costs, not full optimization or hardware cost.",
              "results": []}
    prep_counts = {}
    completed = {}
    if args.resume and args.output.exists():
        previous = json.loads(args.output.read_text(encoding="utf-8"))
        assert previous["compilation"] == output["compilation"]
        assert previous["n"] == n
        completed = {(r["seed"], r["mixer"], r["layers"]): r for r in previous["results"]}
    for r in report["results"]:
        seed, name, angles = r["seed"], r["mixer"], r["angles"]
        key = (seed, name, r["layers"])
        if key in completed:
            cached = completed[key]
            assert cached["angles"] == angles
            assert all(abs(cached[k] - r["best"][k]) < 1e-8 for k in ("energy", "p_opt", "p_valid"))
            output["results"].append(cached)
            prep_counts[name] = cached["preparation"]
            continue
        assert len(angles) == 2*r["layers"]
        coords = generate_instance(n, seed)
        energies = build_cost_hamiltonian(distance_matrix(coords))
        optimum, routes = exact_tsp(distance_matrix(coords))
        assert abs(optimum-r["optimum"]) < 1e-10
        qc = circuits.build_circuit(n, energies, name, angles)
        compiled = compile_circuit(qc)
        if name not in prep_counts:
            prep_counts[name] = counts(compile_circuit(circuits.prepare(n, name)))
        layers = QuantumCircuit(qc.num_qubits)
        for gamma, beta in zip(angles[::2], angles[1::2]):
            circuits.append_cost(layers, energies, gamma, (n-1)**2)
            circuits.append_mixer(layers, n, name, beta)
        layer_counts = counts(compile_circuit(layers))
        module = xy if name == "XY" else row_swap
        reference = module.initial_state(n)
        for gamma, beta in zip(angles[::2], angles[1::2]):
            reference = module.qaoa_layer(reference, energies, n, gamma, beta)
        ref = np.asarray(reference, dtype=complex)
        if name == "Row-Swap":
            ref = np.concatenate((ref, np.zeros(len(ref))))
        actual = Statevector.from_instruction(compiled).data
        fidelity = float(abs(np.vdot(ref, actual))**2)
        assert abs(fidelity-1) < 1e-8
        data_probs = np.abs(actual[:len(energies)])**2
        aux_leakage = float(np.sum(np.abs(actual[len(energies):])**2))
        assert aux_leakage < 1e-10
        optimal = [int(encode_route(route),2) for route in routes]
        valid = [i for i in range(len(energies)) if is_valid(f"{i:09b}", n)]
        metrics = dict(p_opt=float(sum(data_probs[i] for i in optimal)),
                       p_valid=float(sum(data_probs[i] for i in valid)),
                       energy=float(np.dot(data_probs,np.asarray(energies))))
        assert all(abs(metrics[k]-r["best"][k]) < 1e-8 for k in metrics)
        item = dict(seed=seed, mixer=name, layers=r["layers"], angles=angles,
                    optimum=optimum, coordinates=coords, total=counts(compiled),
                    preparation=prep_counts[name], layers_only=layer_counts,
                    fidelity=fidelity, auxiliary_leakage=aux_leakage,
                    **metrics)
        output["results"].append(item)
        # Checkpoint after each configuration.
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(output, indent=2, allow_nan=False), encoding="utf-8")
        print(f"Validated seed={seed} {name} p={r['layers']}: CX={item['total']['cx']}, depth={item['total']['depth']}",flush=True)
    with args.output.with_suffix(".csv").open("w",newline="",encoding="utf-8") as f:
        fields = ["seed","mixer","layers","p_opt","p_valid","energy","qubits","cx_total","cx_preparation","cx_layers_only","depth","fidelity"]
        writer=csv.DictWriter(f,fieldnames=fields)
        writer.writeheader()
        for r in output["results"]:
            writer.writerow({**{k:r[k] for k in ("seed","mixer","layers","p_opt","p_valid","energy","fidelity")},
                             "qubits":r["total"]["qubits"],"cx_total":r["total"]["cx"],
                             "cx_preparation":r["preparation"]["cx"],"cx_layers_only":r["layers_only"]["cx"],"depth":r["total"]["depth"]})


if __name__ == "__main__":
    main()
