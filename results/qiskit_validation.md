# Validacio dels circuits Qiskit

Qiskit 2.6.2. 8 circuits validats contra el simulador propi (fidelitat > 1 - 1e-9).
Cost validat tambe sobre les 512 cadenes de dues instancies.

| Mesclador | Capes | Qubits | CX preparacio | CX capes | CX total | Profunditat total |
|---|---:|---:|---:|---:|---:|---:|
| XY | 1 | 9 | 12 | 96 | 108 | 93 |
| XY | 2 | 9 | 12 | 192 | 204 | 161 |
| Row-Swap | 1 | 10 | 502 | 186 | 688 | 1209 |
| Row-Swap | 2 | 10 | 502 | 372 | 874 | 1422 |

Els totals es compilen conjuntament; poden diferir de sumar components.
Mateixa base u/CX, connectivitat completa, optimitzacio 1, angles generics no nuls.
Row-Swap inclou un auxiliar que torna a zero. Preparacio de permutacions sintetitzada genericament.
Aquests costos son preliminars: no demostren quin mixer es millor amb preparacions optimitzades o maquinari real.