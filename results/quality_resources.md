# Qualitat de QAOA respecte del cost del circuit

10 instancies de quatre ciutats; angles optimitzats de l'experiment principal. No s'ha repetit COBYLA.
S'han construit els circuits existents amb aquests angles, compilat i validat les 40 configuracions contra el simulador propi.

## Protocol

Qiskit 2.6.2; base U/CX; optimization_level=1; seed_transpiler=11; connectivitat completa, sense routing ni soroll.
El cost principal inclou preparacio inicial i totes les capes. S'utilitzen les mateixes condicions que a qiskit_validation.md, ara amb angles optimitzats en lloc d'angles generics.
El pla inicial suggeria una altra base i nivell de compilacio; aqui mantenim el protocol U/CX ja utilitzat per donar continuitat als recomptes. Els resultats depenen del protocol escollit.

## Resum

| Mixer | p | P(opt) mitjana | CX totals min-max | CX preparacio | CX capes min-max | Profunditat min-max |
|---|---:|---:|---:|---:|---:|---:|
| XY | 1 | 9.27% | 108-108 | 12-12 | 96-96 | 93-93 |
| XY | 2 | 17.73% | 204-204 | 12-12 | 192-192 | 161-161 |
| Row-Swap | 1 | 62.67% | 688-688 | 502-502 | 186-186 | 1209-1209 |
| Row-Swap | 2 | 92.07% | 814-874 | 502-502 | 312-372 | 1356-1422 |

## Interpretacio

Cada punt individual representa un circuit per a una instancia, un mixer i una profunditat. Mes a l'esquerra implica menys CX; mes amunt implica mes probabilitat optima ideal.
No s'ha de dividir P(opt) per CX per declarar un guanyador: els dos objectius es comparen conjuntament.
La preparacio es compta al circuit principal. El panell sense preparacio es nomes un diagnostic del seu pes i no descriu una execucio completa.

## Comparacions per instancia

Una configuracio domina una altra si no necessita mes CX, no dona menys P(opt), i es millor en almenys un dels dos objectius. La comparacio es fa nomes dins de la mateixa instancia.

- XY, p=1: dominada en 0/10 instancies entre les quatre configuracions disponibles.
- XY, p=2: dominada en 1/10 instancies entre les quatre configuracions disponibles.
- Row-Swap, p=1: dominada en 0/10 instancies entre les quatre configuracions disponibles.
- Row-Swap, p=2: dominada en 0/10 instancies entre les quatre configuracions disponibles.

## Resultats individuals

| Llavor | Mixer | p | P(opt) | CX totals | CX preparacio | CX capes | Profunditat |
|---|---|---:|---:|---:|---:|---:|---:|
| 11 | XY | 1 | 12.42% | 108 | 12 | 96 | 93 |
| 11 | Row-Swap | 1 | 52.39% | 688 | 502 | 186 | 1209 |
| 11 | XY | 2 | 22.10% | 204 | 12 | 192 | 161 |
| 11 | Row-Swap | 2 | 61.02% | 874 | 502 | 372 | 1422 |
| 22 | XY | 1 | 4.99% | 108 | 12 | 96 | 93 |
| 22 | Row-Swap | 1 | 71.03% | 688 | 502 | 186 | 1209 |
| 22 | XY | 2 | 5.73% | 204 | 12 | 192 | 161 |
| 22 | Row-Swap | 2 | 99.86% | 874 | 502 | 372 | 1422 |
| 33 | XY | 1 | 4.74% | 108 | 12 | 96 | 93 |
| 33 | Row-Swap | 1 | 58.13% | 688 | 502 | 186 | 1209 |
| 33 | XY | 2 | 23.86% | 204 | 12 | 192 | 161 |
| 33 | Row-Swap | 2 | 79.10% | 874 | 502 | 372 | 1422 |
| 44 | XY | 1 | 2.11% | 108 | 12 | 96 | 93 |
| 44 | Row-Swap | 1 | 62.08% | 688 | 502 | 186 | 1209 |
| 44 | XY | 2 | 18.63% | 204 | 12 | 192 | 161 |
| 44 | Row-Swap | 2 | 99.94% | 874 | 502 | 372 | 1422 |
| 55 | XY | 1 | 1.09% | 108 | 12 | 96 | 93 |
| 55 | Row-Swap | 1 | 57.56% | 688 | 502 | 186 | 1209 |
| 55 | XY | 2 | 11.63% | 204 | 12 | 192 | 161 |
| 55 | Row-Swap | 2 | 99.65% | 874 | 502 | 372 | 1422 |
| 66 | XY | 1 | 17.11% | 108 | 12 | 96 | 93 |
| 66 | Row-Swap | 1 | 51.23% | 688 | 502 | 186 | 1209 |
| 66 | XY | 2 | 28.55% | 204 | 12 | 192 | 161 |
| 66 | Row-Swap | 2 | 99.50% | 874 | 502 | 372 | 1422 |
| 77 | XY | 1 | 8.56% | 108 | 12 | 96 | 93 |
| 77 | Row-Swap | 1 | 76.45% | 688 | 502 | 186 | 1209 |
| 77 | XY | 2 | 15.12% | 204 | 12 | 192 | 161 |
| 77 | Row-Swap | 2 | 99.98% | 874 | 502 | 372 | 1422 |
| 88 | XY | 1 | 8.22% | 108 | 12 | 96 | 93 |
| 88 | Row-Swap | 1 | 63.29% | 688 | 502 | 186 | 1209 |
| 88 | XY | 2 | 11.85% | 204 | 12 | 192 | 161 |
| 88 | Row-Swap | 2 | 88.96% | 874 | 502 | 372 | 1422 |
| 99 | XY | 1 | 12.46% | 108 | 12 | 96 | 93 |
| 99 | Row-Swap | 1 | 88.07% | 688 | 502 | 186 | 1209 |
| 99 | XY | 2 | 12.16% | 204 | 12 | 192 | 161 |
| 99 | Row-Swap | 2 | 96.63% | 874 | 502 | 372 | 1422 |
| 110 | XY | 1 | 21.03% | 108 | 12 | 96 | 93 |
| 110 | Row-Swap | 1 | 46.46% | 688 | 502 | 186 | 1209 |
| 110 | XY | 2 | 27.64% | 204 | 12 | 192 | 161 |
| 110 | Row-Swap | 2 | 96.02% | 814 | 502 | 312 | 1356 |

## Limits

Preparacio Row-Swap sintetitzada genericament; no es una cota inferior del seu cost. Estats inicials diferents. Comptatges sense topologia fisica, errors o mesures.
Els costos de components compilats separadament poden no sumar el total compilat conjuntament.
P(opt) es ideal i no es deteriora per acumular portes en aquesta simulacio. No podem inferir fidelitat en maquinari ni temps d'execucio.
CX es el cost d'una execucio del circuit final. El cost de totes les avaluacions de l'optimitzador i els shots no s'inclouen.
Les configuracions p=1,2 no donen pressupostos CX iguals entre mixers. Aquesta figura mostra el compromis dels punts disponibles; no prova qui guanyaria amb profunditats ajustades a un mateix pressupost de portes.
No es demostra avantatge quantic ni superioritat universal d'un mesclador.
