# XY amb mes capes: qualitat respecte del cost

Ampliacio limitada: XY p=3,5,7,9 a les deu instancies n=4. Es reutilitzen XY p=1,2 i Row-Swap p=1,2 anteriors.
Quatre inicis independents, COBYLA amb maxim 300 avaluacions per inici (1.200 per configuracio), tol=1e-6, rhobeg=0.1, angles [0,2*pi]. Seleccio per energia, sense graella ni warm-start.
Els angles inicials es generen amb Random(11+p), com abans. El nombre d'angles creix de 2p i el pressupost de cerca es mante: es compara el protocol sota aquest limit, no la millor qualitat teoricament assolible.

## Resultats mitjans

| Mixer | p | Angles | P(valid) | P(opt) | Gap valid | CX totals min-max | Profunditat min-max | Avaluacions mitjanes | Convergides |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| XY | 1 | 2 | 31.04% | 9.27% | 11.64% | 108-108 | 93-93 | 240.6 | 40/40 |
| XY | 2 | 4 | 55.39% | 17.73% | 9.61% | 204-204 | 161-161 | 915.3 | 22/40 |
| XY | 3 | 6 | 57.59% | 20.72% | 7.22% | 300-300 | 229-229 | 1163.9 | 7/40 |
| XY | 5 | 10 | 73.43% | 25.16% | 8.74% | 432-492 | 321-365 | 1200.0 | 0/40 |
| XY | 7 | 14 | 76.64% | 28.08% | 7.74% | 624-684 | 457-501 | 1200.0 | 0/40 |
| XY | 9 | 18 | 81.90% | 34.26% | 6.34% | 840-876 | 605-637 | 1200.0 | 0/40 |
| Row-Swap | 1 | 2 | 100.00% | 62.67% | 1.64% | 688-688 | 1209-1209 | 1025.0 | 18/40 |
| Row-Swap | 2 | 4 | 100.00% | 92.07% | 0.18% | 814-874 | 1356-1422 | 1199.2 | 1/40 |

## Comparacions properes en CX

- XY p=7 vs Row-Swap p=1: XY te mes P(opt) en 0/10 instancies; diferencia mitjana XY menys Row-Swap = -34.59 punts. Diferencia de CX (XY menys RS): de -64 a -4.
- XY p=9 vs Row-Swap p=2: XY te mes P(opt) en 0/10 instancies; diferencia mitjana XY menys Row-Swap = -57.81 punts. Diferencia de CX (XY menys RS): de -34 a 62.
- Row-Swap p=1 te menys CX i mes P(opt) que XY p=9 en 10/10 instancies. Aquesta dominancia nomes es refereix a CX i P(opt); XY p=9 te menys profunditat.

## Evolucio de XY

- p=3 respecte p=2: energia inferior en 8/10; P(opt) superior en 5/10.
- p=5 respecte p=2: energia inferior en 10/10; P(opt) superior en 8/10.
- p=7 respecte p=2: energia inferior en 10/10; P(opt) superior en 10/10.
- p=9 respecte p=2: energia inferior en 10/10; P(opt) superior en 10/10.

## Interpretacio i limits

Els circuits p=7 i p=9 s'han escollit per acostar el cost de XY al de RS p=1 i p=2, respectivament. Els recomptes reals es comproven amb Qiskit; no s'assumeix igualtat exacta. p=9 pot excedir lleugerament el cost de RS p=2, i mes en alguna instancia amb simplificacions.
Augmentar p amplia la familia de circuits, pero no garanteix que COBYLA trobi millors angles. En les profunditats mes grans, el mateix limit de 300 avaluacions pot ser mes restrictiu: una baixada observada no demostra que el circuit sigui menys expressiu.
Comencem cada cerca amb angles independents. No s'han incorporat les solucions de p menor com a punt de partida o candidat: el millor resultat trobat pot empitjorar en augmentar p.
Comptatges U/CX, nivell 1, seed 11, connectivitat completa. Preparacio inclosa. S'ha validat l'estat compilat i les metriques contra el simulador propi per a cada circuit nou.
Els estats inicials continuen sent diferents. Els recomptes no inclouen totes les avaluacions ni shots i no impliquen rendiment amb soroll, temps fisic o avantatge quantic.
La figura mostra punts disponibles, no una frontera optima global de tots els circuits possibles. No es declara un guanyador dividint P(opt) per CX.

## Resultats per instancia

| Llavor | p XY | P(valid) | P(opt) | Energia | CX totals | Avaluacions | Convergides |
|---|---:|---:|---:|---:|---:|---:|---:|
| 11 | 3 | 67.98% | 16.92% | 2.654634 | 300 | 1200 | 0/4 |
| 11 | 5 | 80.46% | 23.01% | 2.178622 | 492 | 1200 | 0/4 |
| 11 | 7 | 76.35% | 38.31% | 2.177964 | 624 | 1200 | 0/4 |
| 11 | 9 | 86.08% | 36.82% | 1.923850 | 876 | 1200 | 0/4 |
| 22 | 3 | 57.08% | 23.42% | 5.341058 | 300 | 1169 | 1/4 |
| 22 | 5 | 68.45% | 28.36% | 4.568694 | 492 | 1200 | 0/4 |
| 22 | 7 | 79.52% | 20.81% | 4.104790 | 684 | 1200 | 0/4 |
| 22 | 9 | 79.64% | 17.80% | 4.192274 | 876 | 1200 | 0/4 |
| 33 | 3 | 67.88% | 35.55% | 2.594737 | 300 | 1200 | 0/4 |
| 33 | 5 | 81.36% | 33.39% | 2.321043 | 492 | 1200 | 0/4 |
| 33 | 7 | 80.32% | 30.24% | 2.238545 | 684 | 1200 | 0/4 |
| 33 | 9 | 77.59% | 33.43% | 2.394638 | 876 | 1200 | 0/4 |
| 44 | 3 | 53.90% | 21.72% | 3.383098 | 300 | 1026 | 2/4 |
| 44 | 5 | 72.06% | 22.42% | 2.939311 | 492 | 1200 | 0/4 |
| 44 | 7 | 75.59% | 21.71% | 2.842476 | 684 | 1200 | 0/4 |
| 44 | 9 | 89.60% | 35.44% | 2.333910 | 876 | 1200 | 0/4 |
| 55 | 3 | 59.87% | 35.86% | 3.322485 | 300 | 1200 | 0/4 |
| 55 | 5 | 73.49% | 2.09% | 3.149939 | 432 | 1200 | 0/4 |
| 55 | 7 | 70.90% | 13.44% | 3.155818 | 684 | 1200 | 0/4 |
| 55 | 9 | 81.72% | 20.07% | 2.754261 | 876 | 1200 | 0/4 |
| 66 | 3 | 53.61% | 24.36% | 2.665182 | 300 | 1200 | 0/4 |
| 66 | 5 | 73.38% | 30.98% | 2.072465 | 492 | 1200 | 0/4 |
| 66 | 7 | 78.28% | 43.45% | 1.996546 | 684 | 1200 | 0/4 |
| 66 | 9 | 77.17% | 44.10% | 1.998902 | 876 | 1200 | 0/4 |
| 77 | 3 | 58.68% | 7.12% | 3.384201 | 300 | 1137 | 1/4 |
| 77 | 5 | 63.07% | 22.39% | 3.067446 | 492 | 1200 | 0/4 |
| 77 | 7 | 78.30% | 25.51% | 2.605275 | 684 | 1200 | 0/4 |
| 77 | 9 | 81.23% | 30.73% | 2.546031 | 840 | 1200 | 0/4 |
| 88 | 3 | 41.53% | 18.74% | 3.186745 | 300 | 1199 | 1/4 |
| 88 | 5 | 82.99% | 44.51% | 2.137716 | 492 | 1200 | 0/4 |
| 88 | 7 | 70.51% | 20.44% | 2.511637 | 684 | 1200 | 0/4 |
| 88 | 9 | 82.96% | 33.55% | 2.196401 | 876 | 1200 | 0/4 |
| 99 | 3 | 61.36% | 3.85% | 2.627212 | 300 | 1158 | 1/4 |
| 99 | 5 | 66.49% | 25.04% | 2.527004 | 492 | 1200 | 0/4 |
| 99 | 7 | 78.80% | 38.00% | 2.211386 | 684 | 1200 | 0/4 |
| 99 | 9 | 81.71% | 54.11% | 2.117423 | 876 | 1200 | 0/4 |
| 110 | 3 | 53.97% | 19.64% | 2.178556 | 300 | 1150 | 1/4 |
| 110 | 5 | 72.54% | 19.41% | 1.909777 | 492 | 1200 | 0/4 |
| 110 | 7 | 77.83% | 28.87% | 1.733216 | 684 | 1200 | 0/4 |
| 110 | 9 | 81.32% | 36.54% | 1.621749 | 876 | 1200 | 0/4 |