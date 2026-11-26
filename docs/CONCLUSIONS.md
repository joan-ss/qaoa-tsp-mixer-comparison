# Conclusions provisionals — QAOA per al TSP

Actualització: 25 de novembre de 2026.

Aquest document reuneix les conclusions dels experiments completats. Les taules
de `results/` són l'evidència detallada; aquest fitxer n'és la interpretació i es
pot ampliar quan completem una nova fase. No es regenera automàticament amb els
scripts de resum.

## 1. Abast i protocol que hem estudiat

Comparem dues configuracions de QAOA per al TSP: mesclador XY per files i
mesclador Row-Swap. Hem estudiat deu instàncies euclidianes de quatre ciutats,
generades amb les llavors 11, 22, 33, 44, 55, 66, 77, 88, 99 i 110.

- Ciutat inicial fixada; nou qubits de dades.
- Una i dues capes, optimitzades independentment.
- COBYLA sense graella, quatre inicis d'angles per configuració.
- Fins a 300 avaluacions per inici: màxim de 1.200 per configuració.
- Mateixos angles inicials per als dos mescladors en cada profunditat.
- Selecció dels angles per menor energia mitjana, incloent l'estat inicial
  com a alternativa si cap proposta el millora.
- Simulació ideal: probabilitats i energies calculades a partir de les amplituds.

Les proves inicials de graella i graella + COBYLA van servir per explorar el
problema. La comparació actual no és una comparació entre optimitzadors.

## 2. Qualitat de les solucions: Row-Swap obté millors resultats ideals

| Configuració | P(valid) mitjana | P(opt) mitjana | Gap vàlid mitjà |
|---|---:|---:|---:|
| XY, una capa | 31,04% | 9,27% | 11,64% |
| Row-Swap, una capa | 100% | 62,67% | 1,64% |
| XY, dues capes | 55,39% | 17,73% | 9,61% |
| Row-Swap, dues capes | 100% | 92,07% | 0,18% |

P(opt) és la probabilitat ideal per mesura d'obtenir qualsevol ruta òptima amb
els angles seleccionats. No és la probabilitat que COBYLA convergeixi. El gap
vàlid és la longitud mitjana condicionada a una ruta vàlida, dividida per
la longitud òptima, menys u.

**Conclusió:** Row-Swap té més P(opt) que XY en les deu instàncies, tant amb una
capa com amb dues. També obté un gap vàlid mitjà menor.

**Límit de la interpretació:** els estats inicials són diferents. Row-Swap
comença amb una superposició uniforme de rutes vàlides; XY comença amb un
producte d'estats amb un 1 per fila, que inclou configuracions invàlides.
Per tant, comparem configuracions completes. No podem atribuir tota la
diferència exclusivament a l'operació mescladora.

Font: [experiments_10_instances.md](../results/experiments_10_instances.md).

## 3. Restriccions i nombre de capes

Row-Swap conserva les restriccions de ruta en partir d'un estat vàlid; en la
simulació ideal obtenim P(valid)=100%. XY conserva un 1 per fila, però no
garanteix un 1 per columna. Augmentar el nombre de capes millora la seva
validesa mitjana, sense arribar al 100%.

Passar d'una a dues capes redueix l'energia en les deu instàncies per als dos
mescladors. P(opt) millora en 9/10 instàncies per a XY i en 10/10 per a Row-Swap.
Això dona suport a utilitzar dues capes en aquest protocol, però no demostra
que afegir-ne més sempre millori els resultats de l'optimització.

L'excepció d'XY recorda que **minimitzar l'energia no equival exactament a
maximitzar P(opt)**. L'energia té en compte tota la distribució, incloses les
penalitzacions de configuracions invàlides.

Font: [experiments_10_instances.md](../results/experiments_10_instances.md).

## 4. Pressupost d'avaluacions: bona part de la millora arriba aviat

Hem repetit les cerques registrant les millores factibles d'energia, sense
canviar el protocol. Les 40 configuracions reprodueixen les energies finals
i els nombres d'avaluacions de l'experiment anterior.

Per a cada límit es conserva el millor resultat per energia disponible entre
els quatre inicis fins a aquell nombre d'avaluacions per inici. No escollim
els angles segons P(opt). Si una cerca acaba abans, conservem el seu resultat
sense afegir avaluacions fictícies.

| Configuració | P(opt), màxim 50 per inici | P(opt), màxim 300 per inici | Canvi |
|---|---:|---:|---:|
| XY, una capa | 9,27% | 9,27% | Pràcticament nul |
| Row-Swap, una capa | 60,65% | 62,67% | +2,02 punts percentuals |
| XY, dues capes | 16,56% | 17,73% | +1,17 punts percentuals |
| Row-Swap, dues capes | 90,18% | 92,07% | +1,89 punts percentuals |

50 avaluacions per inici són un màxim de 200 en total; 300 per inici són
un màxim de 1.200. Són quatre cerques independents, no quatre capes.

### Conclusions sobre el pressupost

- Amb una capa, XY ja presenta un resultat pràcticament estabilitzat a 50
  avaluacions per inici. Convergir aviat no implica haver trobat un bon òptim.
- Amb dues capes, Row-Swap ja arriba al 90,18% de P(opt) mitjana amb un màxim
  total de 200 avaluacions. La diferència favorable respecte d'XY apareix
  amb el pressupost petit i igual per als dos mètodes; no s'explica només
  pel seu consum final més alt.
- Les avaluacions addicionals encara redueixen l'energia. Amb dues capes,
  passar de 200 a 300 avaluacions **per inici** millora P(opt) mitjana de
  Row-Swap en 0,51 punts. Les millores finals són petites en mitjana.
- En XY amb dues capes, l'excés d'energia normalitzat passa del 93,37% al
  89,05% entre 50 i 300 avaluacions per inici. Per això no afirmem que
  l'energia sigui exactament la mateixa encara que P(opt) canviï poc.
- Aquesta evidència permet considerar pressupostos menors en futures proves
  exploratòries. No hem canviat el pressupost de referència ni hem establert
  que 50 sigui suficient per a cada instància o per a problemes més grans.

### Per què s'arriba a 1.200 avaluacions?

Amb dues capes, Row-Swap consumeix 1.199,2 avaluacions de mitjana i només
1 de les 40 cerques declara convergència. XY consumeix 915,3 de mitjana,
amb 22/40 cerques convergides. Arribar al límit significa esgotar el pressupost
abans de complir el criteri d'aturada de COBYLA; no significa absència de
solucions bones. Les històries mostren que pot haver-hi bona qualitat abans
que l'optimitzador acabi de refinar l'energia.

La tolerància de COBYLA no és una tolerància directa de P(opt), i COBYLA no
rep P(opt) per decidir quan parar. Una baixada puntual de P(opt) mentre
baixa l'energia és compatible amb l'objectiu que estem optimitzant.

**Aquesta comprovació del pressupost es considera completada.** No cal
convertir el miniprojecte en un estudi extens d'optimitzadors.

Fonts: [convergence_summary.md](../results/convergence_summary.md) i
[gràfica d'evolució](../figures/convergence.png).

## 5. Validació i cost dels circuits de Qiskit

S'han validat vuit circuits contra el simulador propi, amb fidelitat superior
a 1−10⁻⁹, i el cost sobre les 512 cadenes de dues instàncies. Això dona suport
a l'equivalència entre les dues implementacions en els casos comprovats.

| Configuració | Qubits | CX totals | Profunditat total |
|---|---:|---:|---:|
| XY, una capa | 9 | 108 | 93 |
| XY, dues capes | 9 | 204 | 161 |
| Row-Swap, una capa | 10 | 688 | 1.209 |
| Row-Swap, dues capes | 10 | 874 | 1.422 |

Condicions: base U/CX, connectivitat completa, nivell d'optimització 1,
angles genèrics no nuls. Row-Swap utilitza un auxiliar que torna a zero.
La seva preparació genèrica de permutacions ja costa 502 CX, davant de
12 CX de preparació d'XY.

**Conclusió:** una millor probabilitat ideal no implica automàticament
un circuit més barat o més fiable en maquinari. En aquesta implementació,
Row-Swap té un cost de portes i profunditat superior. Els valors són
preliminars: no s'ha optimitzat específicament la preparació de Row-Swap,
ni s'ha compilat per a una topologia física concreta. No són costos mínims
demostrats ni un veredicte general sobre el millor mesclador.

Font: [qiskit_validation.md](../results/qiskit_validation.md).

### 5.1. Qualitat respecte de CX amb els angles optimitzats

Hem reutilitzat els circuits de `qiskit_circuits.py` amb els angles finals de
les 40 configuracions, sense tornar a executar COBYLA. Després de compilar-los,
els estats reprodueixen l'energia, P(valid) i P(opt) del simulador propi
amb tolerància de 10⁻⁸. S'inclou la preparació inicial al cost principal.

| Configuració | P(opt) mitjana | CX totals | Profunditat |
|---|---:|---:|---:|
| XY, una capa | 9,27% | 108 | 93 |
| XY, dues capes | 17,73% | 204 | 161 |
| Row-Swap, una capa | 62,67% | 688 | 1.209 |
| Row-Swap, dues capes | 92,07% | 814–874 | 1.356–1.422 |

Mantenim base U/CX, nivell 1 i llavor de compilació 11, com a la comprovació
preliminar. És una desviació documentada de la proposta inicial de base
RZ/SX/X/CX i nivell 3; no barregem els dos protocols als recomptes.

La majoria de recomptes coincideixen amb els angles genèrics. A la llavor
110, Row-Swap amb dues capes té γ₂=0 i la compilació redueix el circuit
a 814 CX. El cost pot dependre dels angles i de les simplificacions.

**Conclusió qualitat–cost:** XY és l'opció de menys CX entre els punts
estudiats; Row-Swap ofereix millor probabilitat òptima ideal amb més CX.
Amb les quatre configuracions d'aquesta primera comparació no apareix un guanyador únic en els dos
objectius. En cada instància, gairebé tots els punts són no dominats:
només XY amb dues capes a la llavor 99 és dominat per XY amb una capa,
que té menys CX i més P(opt).

La preparació genèrica de Row-Swap costa 502 CX i contribueix de manera
important a la diferència. El recompte només de capes és un diagnòstic,
no substitueix el cost de l'execució completa. A més, comptem el circuit
final una vegada, no totes les execucions i mesures de l'optimització.

No s'ha demostrat que XY guanyi a igual pressupost de portes: p=1,2 no
proporcionen pressupostos CX coincidents entre els mescladors. Tampoc
podem deduir el comportament amb soroll només a partir dels recomptes.

Fonts: [quality_resources.md](../results/quality_resources.md),
[CSV de recursos](../results/circuit_resources.csv) i
[P(opt) respecte de CX](../figures/quality_vs_cx.png).

### 5.2. Ampliació de XY a més capes per acostar els pressupostos CX

Hem afegit XY amb p=3,5,7,9 a les mateixes deu instàncies: 40 configuracions
i 160 cerques noves. Mantenim quatre inicis independents i fins a 300
avaluacions per inici, seleccionant sempre per energia. No utilitzem els
angles de profunditats menors com a inicialització. Els 40 circuits nous
compilats reprodueixen els resultats del simulador amb tolerància de 10⁻⁸.

| Configuració | P(valid) mitjana | P(opt) mitjana | CX totals | Cerques convergides |
|---|---:|---:|---:|---:|
| XY, 2 capes (referència) | 55,39% | 17,73% | 204 | 22/40 |
| XY, 3 capes | 57,59% | 20,72% | 300 | 7/40 |
| XY, 5 capes | 73,43% | 25,16% | 432–492 | 0/40 |
| XY, 7 capes | 76,64% | 28,08% | 624–684 | 0/40 |
| XY, 9 capes | 81,90% | 34,26% | 840–876 | 0/40 |
| Row-Swap, 1 capa (referència) | 100% | 62,67% | 688 | 18/40 |
| Row-Swap, 2 capes (referència) | 100% | 92,07% | 814–874 | 1/40 |

**Conclusió:** donar més capes a XY millora la seva qualitat mitjana amb
aquest protocol, però no tanca la diferència observada respecte de Row-Swap.
Amb costos propers, XY p=7 té menys P(opt) que Row-Swap p=1 en totes les
instàncies; XY p=9 també queda per sota de Row-Swap p=2 en totes deu.
Els costos són propers, no exactament iguals, i depenen de les simplificacions
dels angles (el màxim genèric és 12+96p CX en aquesta compilació).

Row-Swap p=1 té menys CX i més P(opt) que XY p=9 en les deu instàncies.
Aquesta dominància és només en els objectius CX i P(opt): XY p=9 continua
tenint menor profunditat (605–637 davant de 1.209). No hi ha una superioritat
en tots els recursos possibles.

**Límit principal:** a p=5,7,9 cap cerca convergeix dins de 300 avaluacions.
El nombre d'angles creix fins a 18, però el pressupost de cerca es manté.
Per tant, no podem afirmar que XY no pugui assolir millor qualitat amb una
optimització diferent o més extensa. La conclusió és sobre el protocol
executat, amb estats inicials diferents, no un límit teòric del mesclador.
Els resultats individuals tampoc són monòtons amb p, encara que les
mitjanes de P(opt) augmentin en aquestes profunditats.

Fonts: [xy_deeper_summary.md](../results/xy_deeper_summary.md),
[recursos dels circuits nous](../results/xy_deeper_resources.csv) i
[gràfica de l'ampliació](../figures/xy_deeper.png).

### 5.3. Comprovació final del pressupost en XY amb 7 capes

Hem ampliat el límit de 300 a 1.000 avaluacions per inici en les instàncies
11, 22 i 33, fixades abans de la prova. Mantenim els mateixos quatre inicis,
14 angles, tolerància, estat inicial, hamiltonià i límits dels angles.
Són 12 cerques repetides, amb un màxim de 4.000 avaluacions per instància.
Els resultats de les històries a 300 reprodueixen exactament els resultats
anteriors d'energia i P(opt), cosa que valida el punt de comparació.

| Llavor | P(opt) amb 300 per inici | P(opt) amb 1.000 per inici |
|---|---:|---:|
| 11 | 38,31% | 39,23% |
| 22 | 20,81% | 24,12% |
| 33 | 30,24% | 30,54% |
| Mitjana de les tres | 29,79% | 31,30% |

L'excés d'energia normalitzat mitjà baixa del 41,79% al 40,16%; la P(valid)
mitjana passa del 78,73% al 79,06%. Aquest excés d'energia inclou les
penalitzacions i no és el gap condicionat a les rutes vàlides.

**Conclusió:** multiplicar per 3,33 el pressupost d'aquestes mateixes cerques
aporta +1,51 punts percentuals de P(opt) mitjana. La millora és modesta i no
tanca la diferència observada amb Row-Swap en aquestes instàncies.
Tanmateix, cap de les 12 cerques convergeix amb 1.000 avaluacions. No podem
afirmar que l'optimització estigui esgotada ni que aquesta sigui la màxima
qualitat possible d'XY. La prova només estudia ampliar aquests inicis; no
compara altres estratègies d'inicialització o optimització.

És una anàlisi complementària de tres instàncies, separada de la comparació
principal amb pressupost igual i de les mitjanes de deu instàncies.
No s'han recomptat les portes amb els nous angles. Donem per acabada aquesta
comprovació limitada per preparar l'informe sense ampliar més l'abast.

Font: [xy_budget_summary.md](../results/xy_budget_summary.md) i
[gràfica de pressupost en XY profund](../figures/xy_budget.png).

## 6. Què podem afirmar i què queda pendent

La conclusió central provisional és que, en aquests deu TSP de quatre
ciutats i amb el protocol fixat, **Row-Swap amb dues capes obté la millor
qualitat ideal de les configuracions estudiades, i aquesta diferència ja
apareix amb pressupostos petits. La implementació de circuit considerada
requereix, però, més recursos que XY.**

Cal mantenir aquestes limitacions a l'informe:

- Deu instàncies petites i una sola mida; no demostrem escalabilitat.
- Un sol conjunt de quatre inicis per profunditat; falta estudiar la
  sensibilitat a altres llavors d'angles.
- Pressupost màxim igual, però consum real variable; no és una comparació
  a temps, nombre de portes o nombre de mesures exactament iguals.
- Estats inicials diferents; no aïllem la contribució del mesclador.
- Probabilitats ideals, sense soroll ni estimació amb un nombre finit de mesures.
- No hi ha execució en ordinador quàntic real ni avantatge quàntic demostrat.
- Les mitjanes poden ocultar diferències entre instàncies. Un gap que es
  mostra com 0,00% per arrodoniment no prova probabilitat òptima del 100%.

Les futures fases s'han de decidir segons el pla del miniprojecte. Ampliar
la mida, provar altres llavors o millorar la preparació són treballs pendents,
no resultats que ja s'hagin obtingut.
