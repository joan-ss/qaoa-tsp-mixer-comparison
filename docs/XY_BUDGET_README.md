# Comprovacio final: pressupost en XY profund

XY p=7, instancies fixades abans de l'experiment: 11,22,33. Quatre inicis,
maxim 1.000 avaluacions per inici (4.000 totals); tol=1e-6, rhobeg=0.1.
Mateixos angles inicials que amb el limit de 300. Sense warm-start.

Copiar les carpetes del ZIP dins de mini_proj. Els fitxers del simulador
no canvien. El nou resum no substitueix la comparacio principal.

## Executar des de mini_proj

```powershell
python experiments/compare.py --seeds 11 22 33 --layers 7 --mixers XY --maxeval 1000 --record-history --output results/xy_budget_1000.json
python experiments/summarize_xy_budget.py
```

La segona ordre nomes analitza dades. Necessita el resultat anterior
results/xy_deeper.json, inclos tambe a l'entrega com a referencia.
L'entorn de l'optimitzacio es el mateix d'abans: numpy 1.26.4,
scipy 1.13.1. Una versio diferent de SciPy pot canviar COBYLA.

## Llegir els resultats

- results/xy_budget_summary.md: taules, interpretacio i limits.
- figures/xy_budget.png o .pdf: evolucio de les tres instancies.
- results/xy_budget_1000.json: angles, energies i histories per inici.

L'eix horitzontal es el limit per inici; el maxim total es quatre vegades
aquest limit. Es selecciona sempre per energia; P(opt) es diagnostica.
Es comprova que a 300 les histories reprodueixen els resultats anteriors.

No s'ha canviat p ni s'ha fet servir el millor angle anterior per reiniciar
la cerca: s'han repetit els mateixos inicis ampliant el limit. No s'han
comptat de nou portes per als angles finals d'aquesta prova complementaria.
No es poden atribuir a les deu instancies les mitjanes d'aquestes tres.
