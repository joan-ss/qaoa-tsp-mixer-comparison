# Miniprojecte QAOA-TSP: XY i Row-Swap

Descomprimeix aquesta carpeta on vulguis. Els papers es mantenen fora.

## Instal·lacio

Obre mini_proj a VS Code. Al terminal, crea un entorn propi:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Si python no funciona, utilitza el cami al teu Python d'Anaconda per crear l'entorn.
Les dependencies no estan incloses al ZIP; cal internet per instal·lar-les.

## Execucio des de mini_proj

```powershell
.\.venv\Scripts\python.exe experiments/compare.py
.\.venv\Scripts\python.exe src/qiskit_circuits.py
.\.venv\Scripts\python.exe src/row_swap.py --check
.\.venv\Scripts\python.exe src/tsp.py --check
```

Per regenerar nomes el resum sense repetir l'optimitzacio:

```powershell
.\.venv\Scripts\python.exe experiments/compare.py --read-results results/comparison_results.json
```

## Carpetes

| Carpeta | Contingut |
|---|---|
| src | Problema TSP, cost, mescladors i circuits Qiskit |
| experiments | Comparacio conjunta |
| experiments/archive | Versions intermedies conservades i compare original |
| results | JSON detallats i taules Markdown |
| figures | Grafiques futures |
| docs | Pla del miniprojecte i documentacio |

Per llegir les taules, obre un .md i prem Ctrl+Shift+V a VS Code.
src/xy.py conserva la versio original de l'usuari; les seves variants
amb COBYLA estan a experiments/archive. compare.py utilitza les funcions
del mesclador de src/xy.py i el seu propi protocol COBYLA comu.

Les dades de results son experiments previs, no una execucio nova.
Comparam configuracions amb estats inicials diferents. Els costos Qiskit
son preliminars i no inclouen soroll ni routing de maquinari.
