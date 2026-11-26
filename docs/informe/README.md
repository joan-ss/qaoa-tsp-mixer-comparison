# Informe del miniprojecte en LaTeX

`informe.tex` és la font editable en català. La carpeta `figures/` conté
les figures PDF i una figura complementària de pressupost; s'ha de conservar al costat del `.tex`.
L'informe té sis blocs de contingut, amb salts de pàgina explícits.

## Compilar

Des d'aquesta carpeta, amb una distribució LaTeX instal·lada:

```powershell
pdflatex informe.tex
pdflatex informe.tex
```

La segona passada resol les referències a taules, figures i bibliografia.
No cal BibTeX: les referències estan incloses a `thebibliography`.
També es pot fer servir `tectonic informe.tex`.

Alternativament, pujar `informe.tex` i `figures/` a un projecte buit
d'Overleaf i seleccionar `informe.tex` com a document principal.

## Contingut

1. Objectiu, codificació del TSP i hamiltonià de cost.
2. Implementacions XY i Row-Swap, estats inicials i COBYLA.
3. Deu instàncies: qualitat ideal i recursos amb angles optimitzats.
4. Comprovació del pressupost amb una i dues capes.
5. XY amb més capes i comprovació de 1.000 avaluacions en tres instàncies.
6. Discussió, limitacions, reproducció i conclusions.

Les dades provenen dels JSON desats del projecte. El document diferencia
els experiments de deu instàncies de la prova complementària de tres;
no atribueix la diferència només al mesclador ni afirma avantatge quàntic.
Els recursos dels angles nous de la prova de 1.000 avaluacions no s'han
comptat de nou. No és un informe d'execució en maquinari real.

Pots posar aquesta carpeta a `mini_proj/report/`. No s'ha modificat
automàticament la carpeta de l'escriptori ni el repositori de GitHub.
