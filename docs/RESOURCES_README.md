# Qualitat respecte de portes CX

Aquest pas reutilitza src/qiskit_circuits.py. Aquell fitxer ja implementa
els circuits amb portes i els valida. Ara s'hi introdueixen els angles
optimitzats de les deu instancies; no es torna a executar COBYLA.

## On posar els fitxers

Copiar el contingut del ZIP dins de mini_proj mantenint les carpetes.
S'afegeixen experiments/circuit_resources.py i summarize_resources.py.
No cal substituir els mixers ni qiskit_circuits.py.
docs/CONCLUSIONS.md actualitza les conclusions acumulades.

## Executar des de mini_proj

```powershell
python experiments/circuit_resources.py results/experiments_10_instances.json --output results/circuit_resources.json
python experiments/summarize_resources.py results/circuit_resources.json --output results/quality_resources.md --figures figures
```

La primera ordre necessita Qiskit. La segona nomes matplotlib i llegeix
els recursos ja calculats. En aquesta execucio s'ha usat Qiskit 2.6.2
amb numpy 2.1.3 i scipy 1.15.3 en una instal·lacio local; el dibuix s'ha
generat separadament amb matplotlib 3.8.4. No cal instal·lar dependencies
si l'entorn del projecte ja executa qiskit_circuits.py i matplotlib.

## Resultats a obrir

- results/quality_resources.md: taules i interpretacio.
- results/circuit_resources.csv: 40 files per analitzar o importar en un full.
- results/circuit_resources.json: angles, coordenades, recursos i validacio.
- figures/quality_vs_cx.png o .pdf: figura central qualitat–cost.
- docs/CONCLUSIONS.md: conclusions acumulades, amb nova seccio 5.1.

## Com llegir la figura

Punts petits: instancies individuals. Punts grans: mitjanes de CX i P(opt).
Color: mixer; forma: nombre de capes. Mes a l'esquerra significa menys CX;
mes amunt significa mes probabilitat optima ideal.

El panell esquerre inclou preparacio: es la comparacio principal.
El dret nomes compta capes: serveix per veure el pes de la preparacio,
pero no representa un circuit complet que es pugui executar des de zero.

Mateix protocol que qiskit_validation: U/CX, nivell 1, llavor 11,
connectivitat completa. Sense soroll, routing fisic, shots ni maquinari real.
El pla inicial suggeria RZ/SX/X/CX nivell 3: aquesta diferencia esta
documentada i no s'han barrejat recomptes de protocols diferents.

No es conclou un guanyador universal. XY gasta menys portes en les
configuracions disponibles; Row-Swap te mes P(opt) amb mes portes.
La preparacio Row-Swap es generica i no optimitzada especificament.
