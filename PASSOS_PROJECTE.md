# Passos realitzats del miniprojecte QAOA–TSP

Resum cronològic fins a l’estat actual del projecte.

1. **Definir el miniprojecte:** comparar QAOA amb mescladors **XY i Row-Swap**, estudiant qualitat i cost dels circuits.

2. **Llegir referències:** revisar el TFG d’inspiració i papers sobre QAOA, mescladors que preserven restriccions i *warm-start*.

3. **Construir el TSP clàssic:** generar ciutats, calcular distàncies euclidianes i trobar l’òptim per enumeració, com a referència.

4. **Codificar les rutes:** fixar la ciutat inicial i representar les altres amb una matriu binària ciutat–posició; quatre ciutats requereixen **nou qubits de dades**.

5. **Construir el cost:** sumar la longitud de la ruta i les penalitzacions per incomplir restriccions. Comprovar les energies i les codificacions.

6. **Implementar el simulador propi:** representar amplituds i aplicar les transformacions de cost i mescla, sense ordinador quàntic físic.

7. **Implementar XY:** preparar un estat W per fila i aplicar rotacions que intercanvien `10 ↔ 01`.

8. **Explorar una capa XY amb graella:** provar **21 × 21 = 441** combinacions d’angles.

9. **Introduir COBYLA:** provar-lo sol i després de la graella, minimitzant l’energia, no directament `P(opt)`.

10. **Passar a dues capes:** començar des dels angles d’una capa amb la segona inicialment nul·la; observar l’estancament i explorar inicialitzacions alternatives.

11. **Adoptar diversos inicis:** establir el protocol de **COBYLA sense graella, amb quatre inicis**, optimitzant independentment cada profunditat.

12. **Implementar Row-Swap:** preparar una superposició de rutes vàlides i mesclar-les preservant totes les restriccions.

13. **Comparar els dos mescladors:** començar amb tres instàncies i ampliar a **deu**, amb una i dues capes i el mateix pressupost màxim.

14. **Crear resultats llegibles:** guardar angles, energies, probabilitats, avaluacions i convergència en JSON; generar taules, mitjanes i gràfiques.

15. **Visualitzar els problemes:** dibuixar les deu instàncies del TSP i les seves rutes òptimes.

16. **Estudiar el pressupost de COBYLA:** comparar **50, 100, 200 i 300 avaluacions per inici**, és a dir, màxims totals de **200 a 1.200** entre quatre inicis.

17. **Construir circuits Qiskit:** implementar preparació, cost i mescladors, i validar-ne l’equivalència amb el simulador propi.

18. **Dibuixar els circuits:** obtenir representacions per blocs, llegibles i descompostes en portes.

19. **Mesurar recursos:** comptar qubits, portes CX i profunditat amb angles optimitzats, incloent la preparació; comparar **qualitat respecte del cost**.

20. **Donar més capes a XY:** provar **3, 5, 7 i 9 capes** en les deu instàncies i comparar-les amb Row-Swap.

21. **Comprovar XY profund amb més pressupost:** repetir **XY de set capes en tres instàncies**, amb els mateixos quatre inicis i fins a **1.000 avaluacions per inici**.

22. **Recollir les conclusions:** Row-Swap obté més probabilitat òptima en el protocol estudiat; XY costa menys per capa. Documentar també inicialitzacions diferents, manca de convergència i altres limitacions.

23. **Redactar l’informe LaTeX:** incloure formulació formal, metodologia, taules, figures, conclusions, referències i annex. Aclarir que **no hem demostrat avantatge respecte d’un resolutor clàssic**.

24. **Ordenar i documentar el projecte:** separar codi, experiments, resultats, figures i documents; arxivar versions antigues, recuperar scripts, crear la guia de fitxers i actualitzar el README.

25. **Publicar-lo a GitHub:** crear el repositori, pujar el projecte i explicar com actualitzar-lo amb els canvis.

**Estat actual:** primera fase experimental completada, amb resultats guardats, circuits validats i informe final.
