# Experiments ampliats: QAOA TSP

## Que inclou aquesta entrega

10 instancies de 4 ciutats; XY i Row-Swap; p=1 i p=2.
Cada configuracio usa quatre inicis COBYLA independents, amb un maxim de 300
avaluacions per inici, tol=1e-6 i rhobeg=0.1. Mateixos angles inicials per als
dos mixers i totes les instancies, generats amb optimizer_seed=11.
Sense graella. La seleccio es fa per energia minima, incloent l'estat inicial
com a alternativa si cap cerca el millora.

Les set instancies noves son 44,55,66,77,88,99,110. S'ajunten amb les tres
existents (11,22,33), que no s'han tornat a optimitzar.

## Fitxers per llegir

- experiments_10_instances.md: resum i taules de les 40 configuracions.
- experiments_10_instances.png: P(opt) per instancia i profunditat.
- experiments_10_instances.json: angles, metriques i detall de les 160 cerques.

## Reproduccio

Entorn utilitzat: Python amb numpy 1.26.4, scipy 1.13.1, matplotlib 3.8.4.
La versio de SciPy es rellevant per al comportament de COBYLA.
Des d'aquesta carpeta:

```powershell
python -m pip install -r requirements_experiments.txt
python compare.py --seeds 11 22 33 --output comparison_results.json
python compare.py --seeds 44 55 66 77 88 99 110 --output comparison_extended.json
python summarize_experiments.py comparison_results.json comparison_extended.json
```

Per regenerar nomes les taules i la figura, executa nomes l'ultima ordre.
Per repetir amb altres angles inicials, usa --optimizer-seed a compare.py i
un --output nou. No barregis resultats amb protocols diferents amb aquest
script de resum.

## Limits

Les configuracions tenen estats inicials diferents. El pressupost maxim es
igual, pero les avaluacions realment consumides poden diferir. Les quatre
inicialitzacions comparteixen una sola llavor; no s'ha fet encara un estudi
de sensibilitat a diferents llavors d'optimitzacio. Son simulacions ideals,
sense soroll, mesures finites ni execucio fisica. No es demostra avantatge
quantic ni superioritat general d'un mixer.
