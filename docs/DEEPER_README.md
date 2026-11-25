# XY amb mes capes

Ampliacio limitada del miniprojecte per respondre si XY millora quan se li
donen mes capes, aprofitant el seu cost CX menor per capa.

## Protocol

- Mateixes deu instancies de quatre ciutats.
- XY p=3,5,7,9 (sis, deu, catorze i divuit angles).
- COBYLA: quatre inicis, maxim 300 avaluacions per inici, tol=1e-6,
  rhobeg=0.1, angles en [0,2*pi]. Sense graella ni warm-start.
- Inicis generats amb Random(11+p), igual que el protocol anterior.
- Reutilitzem els resultats previs XY p=1,2 i Row-Swap p=1,2.
- Comptem els circuits amb angles optimitzats, preparacio inclosa:
  Qiskit 2.6.2, base U/CX, nivell 1, llavor 11, connectivitat completa.

Els costos generics de XY p=7 (684 CX) i p=9 (876 CX) s'apropen als de
Row-Swap p=1 (688) i p=2 (814-874). No es una igualtat exacta de recursos.
La compilacio valida els costos reals de cada instancia.

## Com copiar l'entrega

Copiar el contingut dins de mini_proj mantenint les carpetes. Substituir
experiments/compare.py i experiments/circuit_resources.py per les versions
incloses. Els nous flags de compare son --layers i --mixers; sense aquests
flags, els defaults continuen sent p=1,2 i els dos mixers.
Els moduls de src/ no canvien.

## Executar des de mini_proj

```powershell
python experiments/compare.py --seeds 11 22 33 44 55 66 77 88 99 110 --layers 3 5 7 9 --mixers XY --output results/xy_deeper.json
python experiments/circuit_resources.py results/xy_deeper.json --output results/xy_deeper_resources.json
python experiments/summarize_deeper.py
```

La segona ordre necessita Qiskit. La tercera llegeix resultats, no optimitza,
i espera els fitxers previs results/experiments_10_instances.json i
results/circuit_resources.json. Es poden canviar els camins amb --help.

La primera ordre s'ha executat amb numpy 1.26.4, scipy 1.13.1 i el mateix
simulador que abans. Els recursos s'han calculat amb la instal·lacio local
Qiskit 2.6.2/numpy 2.1.3/scipy 1.15.3, sense repetir COBYLA.

## Fitxers per llegir

- results/xy_deeper_summary.md: resum, comparacions i limits.
- figures/xy_deeper.png o .pdf: evolucio segons capes i qualitat vs CX.
- results/xy_deeper.json: detall de les 160 cerques noves.
- results/xy_deeper_resources.json i .csv: recursos dels 40 circuits nous.
- docs/CONCLUSIONS.md: conclusions acumulades actualitzades.

## Interpretacio

Amb mes capes hi ha mes angles, pero mantenim les mateixes avaluacions.
Aixo pot limitar COBYLA. No s'espera una millora monotona dels resultats
obtinguts des d'inicis aleatoris. Un resultat pitjor no demostra que el
circuit profund no pugui representar una solucio millor.

Tots els resultats son ideals, amb estats inicials diferents entre mixers;
no s'executa maquinari quantic ni es demostra avantatge quantic.
