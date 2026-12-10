# Guia dels fitxers del projecte QAOA–TSP

Revisió de la carpeta `mini_proj` del 26 de novembre de 2026. Cada entrada descriu un fitxer existent; no s’ha modificat ni mogut cap fitxer del projecte original.

## Com orientar-te

- `src/`: implementació del problema, simulador i circuits.
- `experiments/`: programes que executen experiments o generen resums.
- `results/`: dades i taules; els `.json` no s’executen.
- `figures/` i `circuits/`: imatges i figures.
- `docs/`: pla, instruccions, conclusions i informe.

Els `.md` són textos llegibles; els `.py` són programes; els `.json` guarden dades; els `.csv` són taules; els `.tex` són fonts LaTeX. Les versions PNG i PDF d’una figura mostren el mateix contingut en formats diferents.

## Arrel de mini_proj

**`.gitignore`** — Indica a Git quins fitxers ha d’ignorar, com entorns Python, memòries cau, credencials i ZIP de distribució.

**`README.md`** — Presentació del projecte, estructura de carpetes i ordres bàsiques per instal·lar dependències i executar les comparacions.

**`Resum_conceptes_QAOA_TSP.pdf`** — Resum dels conceptes del projecte: QAOA, capes, amplituds, cost, mescladors i optimització clàssica.

## circuits/

**`circuit_Row-Swap.png`** — Circuit QAOA amb Row-Swap: esquema per blocs de preparació, cost i mescla. Format PNG per visualitzar o incorporar a documents.

**`circuit_Row-Swap_complet.pdf`** — Circuit QAOA amb Row-Swap: representació descomposta amb moltes portes. Format PDF per visualitzar o incorporar a documents.

**`circuit_Row-Swap_complet.png`** — Circuit QAOA amb Row-Swap: representació descomposta amb moltes portes. Format PNG per visualitzar o incorporar a documents.

**`circuit_Row-Swap_llegible.pdf`** — Circuit QAOA amb Row-Swap: representació llegible que conserva portes de nivell més alt. Format PDF per visualitzar o incorporar a documents.

**`circuit_Row-Swap_llegible.png`** — Circuit QAOA amb Row-Swap: representació llegible que conserva portes de nivell més alt. Format PNG per visualitzar o incorporar a documents.

**`circuit_XY.png`** — Circuit QAOA amb XY: esquema per blocs de preparació, cost i mescla. Format PNG per visualitzar o incorporar a documents.

**`circuit_XY_complet.pdf`** — Circuit QAOA amb XY: representació descomposta amb moltes portes. Format PDF per visualitzar o incorporar a documents.

**`circuit_XY_complet.png`** — Circuit QAOA amb XY: representació descomposta amb moltes portes. Format PNG per visualitzar o incorporar a documents.

**`circuit_XY_llegible.pdf`** — Circuit QAOA amb XY: representació llegible que conserva portes de nivell més alt. Format PDF per visualitzar o incorporar a documents.

**`circuit_XY_llegible.png`** — Circuit QAOA amb XY: representació llegible que conserva portes de nivell més alt. Format PNG per visualitzar o incorporar a documents.

## docs/

**`CONCLUSIONS.md`** — Reuneix la interpretació dels experiments i les conclusions acumulades. És un document redactat manualment i no es regenera automàticament amb els resums.

**`CONVERGENCE_README.md`** — Explica l’experiment del pressupost de COBYLA, com executar-lo i com interpretar els límits per inici i les gràfiques.

**`DEEPER_README.md`** — Documenta l’ampliació d’XY a 3, 5, 7 i 9 capes, el protocol utilitzat i les ordres per obtenir resultats, recursos i resums.

**`EXPERIMENTS_README.md`** — Explica la comparació principal de deu instàncies i com es van ajuntar les tres inicials amb les set noves. Algunes ordres conserven rutes de l’organització anterior.

**`Proyecto_Fase_1_QAOA_TSP.pdf`** — Pla inicial del projecte: objectius, abast i passos previstos per comparar les configuracions QAOA per al TSP.

**`QISKIT_README.md`** — Instruccions per construir i validar els circuits Qiskit. Aclareix que aquesta validació reutilitza angles i no torna a optimitzar-los.

**`RESOURCES_README.md`** — Explica com comptar portes i profunditat amb angles optimitzats i com llegir la comparació qualitat–CX, incloent preparació de l’estat.

**`XY_BUDGET_README.md`** — Documenta la prova final d’XY amb set capes, tres instàncies i fins a 1.000 avaluacions per inici. Explica la comparació amb el pressupost anterior.

## docs/informe/

**`README.md`** — Instruccions de compilació local o amb Overleaf i explicació dels materials de l’informe. La llista de continguts encara descriu l’estructura anterior de sis blocs.

## docs/informe/figures/

**`convergence.pdf`** — Evolució de l’energia i la probabilitat òptima segons el pressupost de COBYLA, per XY i Row-Swap amb una i dues capes. Còpia inclosa amb l’informe per poder-lo compilar.

**`quality_vs_cx.pdf`** — Comparació de la probabilitat òptima respecte de les portes CX: circuit complet i diagnòstic sense preparació de l’estat. Còpia inclosa amb l’informe per poder-lo compilar.

**`xy_budget.pdf`** — Evolució d’XY amb set capes en les tres instàncies de la prova de pressupost ampliat fins a 1.000 avaluacions per inici. Còpia inclosa amb l’informe per poder-lo compilar.

**`xy_deeper.pdf`** — Qualitat d’XY en augmentar les capes i comparació amb Row-Swap i amb el recompte de portes CX. Còpia inclosa amb l’informe per poder-lo compilar.

## docs/informe/

**`informe.pdf`** — Informe final compilat, amb formulació del TSP, metodologia, resultats, limitacions i discussió sobre la manca d’evidència d’avantatge quàntic.

**`informe.tex`** — Codi font LaTeX editable de l’informe. Canviar aquest fitxer i recompilar permet modificar el PDF.

## docs/

**`requirements_experiments.txt`** — Versions de NumPy, SciPy i Matplotlib utilitzades en els experiments originals. Serveix per reproduir el comportament de COBYLA d’aquell entorn.

## experiments/archive/

**`compare.py`** — Versió anterior del comparador conjunt d’XY i Row-Swap amb una i dues capes. Es conserva com a historial; el comparador actual és experiments/compare.py.

**`xy_COBYLA.py`** — Prova inicial d’XY amb una capa i COBYLA sense graella, amb cinc inicialitzacions aleatòries reproduïbles. Correspon a una fase exploratòria del projecte.

**`xy_Graella_COBYLA.py`** — Prova d’XY amb una capa: primer avalua la graella de 441 angles i després inicia COBYLA des del millor punt trobat.

**`xy_Graella_COBYLA2.py`** — Prova històrica que passa d’una a dues capes XY després d’optimitzar la primera amb graella i COBYLA. Serveix per entendre l’experiment inicial d’afegir una capa.

## experiments/

**`circuit_resources.py`** — Llegeix els angles ja optimitzats, compila els circuits i compta portes CX i profunditat. Valida els resultats contra el simulador i exporta JSON i CSV.

**`compare.py`** — Executa el protocol comú de comparació amb COBYLA i diversos inicis, sense graella. Permet triar instàncies, capes, mescladors i pressupost, i desar l’historial.

**`summarize_convergence.py`** — Llegeix les històries de COBYLA i compara la qualitat amb diferents límits d’avaluacions per inici. Genera resums i gràfiques sense repetir l’optimització.

**`summarize_deeper.py`** — Resumeix XY amb més capes i el compara amb les referències XY i Row-Swap anteriors. Combina qualitat i recursos en taules i figures.

**`summarize_resources.py`** — Genera taules i figures de qualitat respecte del nombre de portes CX a partir dels recursos ja calculats. No torna a executar COBYLA ni necessita Qiskit per dibuixar.

**`summarize_xy_budget.py`** — Analitza la prova d’XY profund amb 1.000 avaluacions per inici i la compara amb el límit anterior de 300. Genera el resum i la figura de sensibilitat al pressupost.

## figures/

**`10instancies`** — Imatge en format PNG guardada sense extensió. És un fitxer, no una carpeta; cal afegir .png al nom per facilitar-ne l’obertura.

**`README.md`** — Nota breu que identifica aquesta carpeta com a destinació de les gràfiques del projecte.

**`convergence.pdf`** — Evolució de l’energia i la probabilitat òptima segons el pressupost de COBYLA, per XY i Row-Swap amb una i dues capes. Versió PDF de la figura.

**`convergence.png`** — Evolució de l’energia i la probabilitat òptima segons el pressupost de COBYLA, per XY i Row-Swap amb una i dues capes. Versió PNG de la figura.

**`experiments_10_instances.png`** — Gràfica de la probabilitat de ruta òptima de les deu instàncies, comparant XY i Row-Swap amb una i dues capes.

**`mermaid-diagram.png`** — Diagrama del bucle híbrid de QAOA amb dues capes: preparació, cost i mescla, energia, actualització COBYLA i repetició dels quatre inicis.

**`quality_vs_cx.pdf`** — Comparació de la probabilitat òptima respecte de les portes CX: circuit complet i diagnòstic sense preparació de l’estat. Versió PDF de la figura.

**`quality_vs_cx.png`** — Comparació de la probabilitat òptima respecte de les portes CX: circuit complet i diagnòstic sense preparació de l’estat. Versió PNG de la figura.

**`xy_budget.pdf`** — Evolució d’XY amb set capes en les tres instàncies de la prova de pressupost ampliat fins a 1.000 avaluacions per inici. Versió PDF de la figura.

**`xy_budget.png`** — Evolució d’XY amb set capes en les tres instàncies de la prova de pressupost ampliat fins a 1.000 avaluacions per inici. Versió PNG de la figura.

**`xy_deeper.pdf`** — Qualitat d’XY en augmentar les capes i comparació amb Row-Swap i amb el recompte de portes CX. Versió PDF de la figura.

**`xy_deeper.png`** — Qualitat d’XY en augmentar les capes i comparació amb Row-Swap i amb el recompte de portes CX. Versió PNG de la figura.

## Arrel de mini_proj

**`requirements.txt`** — Dependències de l’entorn principal, incloent Qiskit, NumPy, SciPy i Matplotlib. Les versions difereixen de les de l’entorn dels experiments originals.

## results/

**`circuit_resources.csv`** — Versió tabular dels recursos dels quaranta circuits, adequada per obrir amb Excel o analitzar amb altres programes.

**`circuit_resources.json`** — Recursos i validació dels quaranta circuits amb els angles optimitzats de les deu instàncies. Inclou preparació, capes, portes, profunditat i mètriques.

**`comparison_extended.json`** — Dades de les set instàncies afegides (44 a 110): vint-i-vuit configuracions. Completa les tres instàncies de comparison_results.json.

**`comparison_results.json`** — Dades de les tres instàncies inicials (11, 22 i 33): dotze configuracions XY/Row-Swap amb una i dues capes, incloent angles i mètriques.

**`comparison_results.md`** — Presentació llegible de la comparació de les tres instàncies inicials, amb taules de resultats.

**`convergence_results.json`** — Resultats i històries de les quaranta configuracions d’una i dues capes. Permet reconstruir quina solució s’obtenia amb diferents límits d’avaluacions.

**`convergence_summary.json`** — Resum numèric de la qualitat i les avaluacions per a cada pressupost estudiat. És una sortida derivada de convergence_results.json.

**`convergence_summary.md`** — Taula llegible que compara els pressupostos de 50, 100, 200 i 300 avaluacions per inici, amb la interpretació de les diferències.

**`experiments_10_instances.json`** — Conjunt principal que uneix les tres instàncies inicials i les set afegides: quaranta configuracions amb resultats i informació de les cerques.

**`experiments_10_instances.md`** — Taules i resum llegible de la comparació principal de deu instàncies; és una de les entrades principals per consultar els resultats.

**`qiskit_validation.json`** — Dades de les comprovacions d’equivalència entre els circuits Qiskit i el simulador propi, juntament amb recursos preliminars i condicions de validació.

**`qiskit_validation.md`** — Resum llegible de les comprovacions Qiskit. Serveix per consultar si els circuits implementen el mateix comportament ideal que el simulador.

**`quality_resources.md`** — Taules i interpretació de la qualitat respecte del cost dels circuits, amb portes CX i preparació de l’estat inclosa.

**`xy_budget_1000.json`** — Històries i resultats d’XY amb set capes en les instàncies 11, 22 i 33, amb quatre inicis i fins a 1.000 avaluacions cadascun.

**`xy_budget_summary.json`** — Resum numèric de la sensibilitat d’XY profund al pressupost, calculat a partir de la prova amb 1.000 avaluacions i la referència anterior.

**`xy_budget_summary.md`** — Comparació llegible dels límits de 300 i 1.000 avaluacions per inici: millora de qualitat, convergència i límits de la prova de tres instàncies.

**`xy_deeper.json`** — Resultats d’XY amb 3, 5, 7 i 9 capes en deu instàncies: quaranta configuracions optimitzades amb quatre inicis i límit de 300 avaluacions per inici.

**`xy_deeper_resources.csv`** — Versió en taula dels recursos dels circuits XY amb més capes, per consultar o importar en un full de càlcul.

**`xy_deeper_resources.json`** — Recompte i validació dels circuits d’XY amb més capes, emprant els angles obtinguts a xy_deeper.json.

**`xy_deeper_summary.json`** — Resum numèric de l’ampliació de capes XY, amb mètriques agregades i comparacions amb les referències anteriors.

**`xy_deeper_summary.md`** — Taules i conclusions llegibles sobre si augmentar les capes d’XY millora els resultats i com augmenta el cost del circuit.

## src/

**`cost.py`** — Construeix les energies del TSP: longitud de ruta més penalitzacions per incomplir restriccions. Verifica el cost i la separació de l’òptim respecte de configuracions invàlides.

**`qiskit_circuits.py`** — Construeix circuits Qiskit equivalents al simulador i en valida l’estat, fins a fase global. Inclou preparació, cost i mescla; Row-Swap utilitza un qubit auxiliar.

**`row_swap.py`** — Implementa l’estat uniforme de rutes vàlides i el mesclador Row-Swap. Executat directament, permet comprovacions o una cerca COBYLA amb quatre inicis.

**`tsp.py`** — Genera les ciutats i distàncies, codifica i valida rutes i troba l’òptim per enumeració clàssica. També permet dibuixar una ruta.

**`visualitzacio_circuit.py`** — Dibuixa i desa circuits XY i Row-Swap de dues capes amb angles d’exemple. Conserva portes com H, RZ, CSWAP, RXX i RYY per facilitar-ne la lectura.

**`xy.py`** — Implementa l’estat inicial i les rotacions XY del simulador propi. Executat directament, fa l’exemple original d’una capa amb una graella de 441 parelles d’angles.

## Observacions útils

S’han documentat 79 fitxers. No es llisten els fitxers interns de Git ni les memòries cau de Python.

El programa `experiments/summarize_experiments.py`, recuperat després de la revisió inicial d’aquesta guia, permet regenerar les taules de les deu instàncies a partir dels JSON desats, sense repetir l’optimització. Genera un JSON combinat, un resum Markdown i una gràfica PNG; l’ordre d’execució és al `README.md`, a l’apartat «Consultar i regenerar resultats». No hi ha el generador `visualize_instances.py`: la imatge `10instancies` no és aquest programa.

Els fitxers `comparison_results.json` i `comparison_extended.json` són els dos orígens del conjunt combinat `experiments_10_instances.json`; no són tres experiments completament independents.

Per llegir l’estat del projecte, comença per `docs/informe/informe.pdf`, `docs/CONCLUSIONS.md` i els resums `.md` de `results/`. Per executar una comparació nova, el punt d’entrada és `experiments/compare.py`.

Pots copiar aquesta guia a `docs/GUIA_FITXERS.md` i obrir-la amb la previsualització Markdown de VS Code (Ctrl+Shift+V).
