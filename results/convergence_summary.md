# Evolucio de COBYLA: comprovacio del pressupost

10 instancies TSP de quatre ciutats. XY i Row-Swap, p=1 i p=2; quatre inicis, maxim 300 avaluacions per inici.
Mateixos angles inicials i parametres que l'experiment anterior. S'han repetit les cerques per registrar les millores; no es podien reconstruir dels resultats finals.

## Com es comparen els pressupostos

Per a cada pressupost b, es pren el millor resultat d'energia dels quatre inicis fins a b avaluacions cadascun. El maxim disponible es 4*b. Si un inici ja ha convergit, es conserva el seu resultat sense afegir avaluacions ficticies.
Les histories registren nomes les millores factibles d'energia; entre millores el resultat es mante constant. P(opt) es la dels angles seleccionats per energia i pot baixar.
Aquesta comparacio es per limit disponible igual, no per consum real exacte ni per temps de maquinari. Les mesures P(opt) son nomes diagnostics i no dirigeixen COBYLA.

## Resultats mitjans

| Mixer | p | Maxim per inici | Maxim total | Energia/optim - 1 | P(opt) | Avaluacions reals mitjanes |
|---|---:|---:|---:|---:|---:|---:|
| XY | 1 | 50 | 200 | 126.94% | 9.27% | 197.0 |
| XY | 1 | 100 | 400 | 126.94% | 9.27% | 236.7 |
| XY | 1 | 200 | 800 | 126.94% | 9.27% | 240.6 |
| XY | 1 | 300 | 1200 | 126.94% | 9.27% | 240.6 |
| Row-Swap | 1 | 50 | 200 | 1.81% | 60.65% | 200.0 |
| Row-Swap | 1 | 100 | 400 | 1.67% | 62.35% | 400.0 |
| Row-Swap | 1 | 200 | 800 | 1.64% | 62.66% | 765.4 |
| Row-Swap | 1 | 300 | 1200 | 1.64% | 62.67% | 1025.0 |
| XY | 2 | 50 | 200 | 93.37% | 16.56% | 200.0 |
| XY | 2 | 100 | 400 | 90.70% | 16.59% | 398.7 |
| XY | 2 | 200 | 800 | 90.10% | 16.88% | 707.6 |
| XY | 2 | 300 | 1200 | 89.05% | 17.73% | 915.3 |
| Row-Swap | 2 | 50 | 200 | 0.44% | 90.18% | 200.0 |
| Row-Swap | 2 | 100 | 400 | 0.33% | 89.73% | 400.0 |
| Row-Swap | 2 | 200 | 800 | 0.21% | 91.56% | 800.0 |
| Row-Swap | 2 | 300 | 1200 | 0.18% | 92.07% | 1199.2 |

## Millora de 200 a 300 avaluacions per inici

- XY, p=1: energia millora en 0/10 instancies; reduccio mitjana de l'exces d'energia: 0.000 punts percentuals; canvi mitja de P(opt): +0.000 punts.
- Row-Swap, p=1: energia millora en 5/10 instancies; reduccio mitjana de l'exces d'energia: 0.000 punts percentuals; canvi mitja de P(opt): +0.010 punts.
- XY, p=2: energia millora en 6/10 instancies; reduccio mitjana de l'exces d'energia: 1.056 punts percentuals; canvi mitja de P(opt): +0.843 punts.
- Row-Swap, p=2: energia millora en 10/10 instancies; reduccio mitjana de l'exces d'energia: 0.031 punts percentuals; canvi mitja de P(opt): +0.509 punts.

## Limits

Energia/optim - 1 inclou les penalitzacions de rutes invalides: NO es el gap condicionat a rutes valides. Es normalitza per comparar instancies amb longituds diferents.
Els estats inicials de XY i Row-Swap son diferents. Aquesta comprovacio no ailla l'efecte del mixer.
Les mitjanes poden ocultar instancies que necessiten mes avaluacions. No es canvia el pressupost final nomes a partir d'una mitjana.
No es prova que 300 sigui suficient ni que una cerca que s'atura abans tingui millor qualitat. Simulacio ideal; sense avantatge quantic demostrat.
