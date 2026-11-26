# XY profund: efecte del pressupost de COBYLA

Comprovacio complementaria: tres instancies prefixades (11,22,33), XY p=7, quatre inicis, tol=1e-6, rhobeg=0.1. Sense graella ni warm-start.
El maxim passa de 300 a 1.000 avaluacions per inici: de 1.200 a 4.000 per configuracio. No es una nova comparacio entre mixers a pressupost igual.
Es repeteixen les cerques des dels mateixos angles inicials. Es registra cada millora factible i es selecciona sempre per energia, no per P(opt).

## Resultats per instancia

| Llavor | Maxim per inici | P(valid) | P(opt) | Energia | Gap valid | Avaluacions reals | Cerques convergides |
|---|---:|---:|---:|---:|---:|---:|---:|
| 11 | 300 | 76.35% | 38.31% | 2.177964 | 2.13% | 1200 | 0/4 |
| 11 | 1000 | 76.02% | 39.23% | 2.169092 | 1.69% | 4000 | 0/4 |
| 22 | 300 | 79.52% | 20.81% | 4.104790 | 7.52% | 1200 | 0/4 |
| 22 | 1000 | 81.13% | 24.12% | 3.994285 | 6.29% | 4000 | 0/4 |
| 33 | 300 | 80.32% | 30.24% | 2.238545 | 2.22% | 1200 | 0/4 |
| 33 | 1000 | 80.02% | 30.54% | 2.229691 | 2.42% | 4000 | 0/4 |

## Mitjanes de les tres instancies

| Maxim per inici | Maxim total | P(valid) | P(opt) | Energia/optim - 1 | Avaluacions reals mitjanes |
|---|---:|---:|---:|---:|---:|
| 300 | 1200 | 78.73% | 29.79% | 41.79% | 1200.0 |
| 500 | 2000 | 78.92% | 30.00% | 41.15% | 2000.0 |
| 750 | 3000 | 79.08% | 30.48% | 40.62% | 3000.0 |
| 1000 | 4000 | 79.06% | 31.30% | 40.16% | 4000.0 |

## Interpretacio i limits

P(opt) mitjana: canvi de +1.51 punts percentuals entre 300 i 1.000 avaluacions per inici.
Cerques convergides amb 1.000: 0/12.
Les histories fins a 300 reprodueixen les energies i P(opt) de la prova anterior: els punts de partida son els mateixos.
L'energia del millor candidat no empitjora quan ampliem el prefix d'una mateixa cerca. P(opt) pot baixar perque no es l'objectiu optimitzat.
Tres instancies no permeten generalitzar a les deu. El pressupost superior estudia sensibilitat a l'esforc classic; no substitueix els resultats originals.
Si no es declara convergencia amb 1.000, no es pot donar per esgotada la capacitat d'optimitzacio ni concloure un limit teoric d'XY.
No s'han canviat el mixer, l'estat inicial, la penalitzacio, el nombre de capes o els limits dels angles. No s'han recomptat les portes dels nous angles: aquesta prova tracta el pressupost classic.
Simulacio ideal, sense shots ni maquinari real. No prova avantatge quantic.
