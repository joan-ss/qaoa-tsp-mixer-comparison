from pathlib import Path

import matplotlib.pyplot as plt

from qiskit_circuits import prepare, append_cost, append_mixer
from cost import build_cost_hamiltonian
from tsp import generate_instance, distance_matrix


# Problema TSP
n = 4
ciutats = generate_instance(n, seed=11)
energies = build_cost_hamiltonian(distance_matrix(ciutats))

# Dues capes: (gamma1, beta1), (gamma2, beta2)
# Angles d'exemple
angles = [(0.27, 0.83), (0.59, 1.17)]

carpeta = Path("circuits")
carpeta.mkdir(exist_ok=True)


for mixer in ["XY", "Row-Swap"]:

    # Conté la preparació inicial com a StatePreparation.
    circuit = prepare(n, mixer)
    circuit.barrier()

    for gamma, beta in angles:
        # Afegim les portes directament, sense empaquetar-les
        append_cost(circuit, energies, gamma, (n - 1)**2)
        circuit.barrier()

        append_mixer(circuit, n, mixer, beta)
        circuit.barrier()

    print(f"\nQAOA {mixer}, p={len(angles)}")
    print(f"Operacions: {dict(circuit.count_ops())}")

    # Sense transpile: conservem H, RZ, CSWAP, RXX, RYY...
    fig = circuit.draw(
        output="mpl",
        fold=50,
        idle_wires=True
    )

    nom = carpeta / f"circuit_{mixer}_llegible"

    fig.savefig(
        nom.with_suffix(".png"),
        dpi=150,
        bbox_inches="tight"
    )
    fig.savefig(
        nom.with_suffix(".pdf"),
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)