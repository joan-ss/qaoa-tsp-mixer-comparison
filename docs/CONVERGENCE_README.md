# Comprovacio limitada del pressupost de COBYLA

Objectiu: complementar la comparacio XY vs Row-Swap amb l'evolucio de la
qualitat dins del mateix pressupost. No s'afegeixen optimitzadors ni mixers.

## Fitxers

- experiments/compare.py: versio amb --record-history opcional. L'algorisme
  i la seleccio per energia no canvien. Sense el flag no desa histories.
- experiments/summarize_convergence.py: llegeix histories i fa taules i figures.
- results/convergence_results.json: resultats i millores per inici.
- results/convergence_summary.md: taula amb pressupostos i interpretacio.
- figures/convergence.png i .pdf: mitjanes de les deu instancies.

Copiar el contingut del ZIP dins de mini_proj, respectant les carpetes.
Substituir experiments/compare.py per aquesta versio. Els moduls de src/
es mantenen; no s'ha modificat la carpeta de l'escriptori automaticament.

## Executar des de mini_proj

```powershell
python experiments/compare.py --seeds 11 22 33 44 55 66 77 88 99 110 --record-history --output results/convergence_results.json
python experiments/summarize_convergence.py results/convergence_results.json --output results/convergence_summary --figures figures
```

La segona ordre nomes genera taules i grafiques; no optimitza.
Entorn utilitzat: numpy 1.26.4, scipy 1.13.1, matplotlib 3.8.4.
Altres versions de SciPy poden modificar el recorregut de COBYLA.

## Lectura correcta

L'eix horitzontal es el maxim disponible total, repartit igual entre els
quatre inicis: 200 significa 50 per inici, no 200 seguits del primer inici.
Per a cada punt s'escull el millor resultat factible per energia. Si una
cerca acaba abans, es conserva el resultat sense consumir proves extra.
P(opt) es diagnostica, no es fa servir per escollir angles.

Energia/optim - 1 inclou penalitzacions per invalidesa. No s'ha de confondre
amb el gap valid de la taula anterior. Es mostra en percentatge amb escala
symlog (lineal fins a 0.1%) per visualitzar els dos mixers conjuntament.

Les histories poden retrocedir en P(opt), pero mai en la millor energia.
No demostren que mes proves siguin sempre necessaries o suficients.
Els estats inicials continuen sent diferents.

## Validacio

Les 40 configuracions reprodueixen les energies i el nombre d'avaluacions
de l'experiment anterior. Les histories tenen energies estrictament
decreixents i el resultat a 300 coincideix amb el resultat final desat.
