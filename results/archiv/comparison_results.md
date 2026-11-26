# Comparacio XY i Row-Swap

4 ciutats. Simulacio ideal, sense soroll.
Resultat conservat: el de menys energia entre totes les cerques i l'estat inicial.

## Instancia 11

Longitud optima exacta: **1.508715**

| Mesclador | Capes | Rutes valides | Rutes optimes | Cost de rutes valides | Energia | Avaluacions | Cerques convergides |
|---|---:|---:|---:|---:|---:|---:|---:|
| XY | 1 | 40.48% | 12.42% | 1.544317 | 3.374232 | 223 | 4/4 |
| Row-Swap | 1 | 100.00% | 52.39% | 1.523282 | 1.523282 | 712 | 4/4 |
| XY | 2 | 68.51% | 22.10% | 1.551155 | 2.849536 | 796 | 3/4 |
| Row-Swap | 2 | 100.00% | 61.02% | 1.514861 | 1.514861 | 1192 | 1/4 |

**Abans de QAOA:**

- XY: rutes valides 22.22%; rutes optimes 7.41%.
- Row-Swap: rutes valides 100.00%; rutes optimes 33.33%.

## Instancia 22

Longitud optima exacta: **2.941782**

| Mesclador | Capes | Rutes valides | Rutes optimes | Cost de rutes valides | Energia | Avaluacions | Cerques convergides |
|---|---:|---:|---:|---:|---:|---:|---:|
| XY | 1 | 18.02% | 4.99% | 3.058279 | 7.078117 | 206 | 4/4 |
| Row-Swap | 1 | 100.00% | 71.03% | 2.974078 | 2.974078 | 1061 | 3/4 |
| XY | 2 | 67.62% | 5.73% | 3.297667 | 4.961822 | 884 | 2/4 |
| Row-Swap | 2 | 100.00% | 99.86% | 2.941932 | 2.941932 | 1200 | 0/4 |

**Abans de QAOA:**

- XY: rutes valides 22.22%; rutes optimes 7.41%.
- Row-Swap: rutes valides 100.00%; rutes optimes 33.33%.

## Instancia 33

Longitud optima exacta: **1.582203**

| Mesclador | Capes | Rutes valides | Rutes optimes | Cost de rutes valides | Energia | Avaluacions | Cerques convergides |
|---|---:|---:|---:|---:|---:|---:|---:|
| XY | 1 | 29.88% | 4.74% | 1.930570 | 3.938381 | 221 | 4/4 |
| Row-Swap | 1 | 100.00% | 58.13% | 1.587687 | 1.587687 | 796 | 4/4 |
| XY | 2 | 64.45% | 23.86% | 1.754112 | 3.099619 | 734 | 3/4 |
| Row-Swap | 2 | 100.00% | 79.10% | 1.584943 | 1.584943 | 1200 | 0/4 |

**Abans de QAOA:**

- XY: rutes valides 22.22%; rutes optimes 7.41%.
- Row-Swap: rutes valides 100.00%; rutes optimes 33.33%.

## Com llegir els resultats

- Rutes valides i optimes: probabilitats per mesura; com mes altes, millor.
- Cost de rutes valides: longitud mitjana si el resultat es valid; com mes a prop de l'optim, millor.
- Energia: objectiu que minimitza COBYLA; inclou penalitzacions per rutes invalides.
- Avaluacions: proves d'angles realment consumides, sumant totes les cerques.
- Cerques convergides: les que han complert el criteri d'aturada; no garanteix un optim global.

## Protocol i limits

COBYLA: 4 inicis, maxim 300 avaluacions per inici, tolerancia 1e-06. Mateixos angles inicials per als dos mescladors; sense graella.
El pressupost maxim es igual; el consum real pot ser diferent.
XY i Row-Swap parteixen d'estats inicials diferents. Aquests resultats comparen les configuracions completes.
Encara no es compten portes, profunditat ni preparacio dels estats: no demostren un avantatge en recursos.
