# Publicar la web a GitHub Pages

La web és a `docs/index.html`. És HTML, CSS i JavaScript estàtic: no necessita
React, npm, un servidor d’aplicacions ni un procés de compilació. Les fonts i
les dades són locals; també funciona obrint l’HTML directament.

El repositori local ja té configurat aquest remot:

https://github.com/joan-ss/qaoa-tsp-mixer-comparison

## 1. Mira la web al teu ordinador

Obre `docs/index.html` amb el navegador. Des de PowerShell, situat a l’arrel
del projecte, pots fer:

```powershell
Start-Process .\docs\index.html
```

Comprova el mapa, el canvi de ruta, els dos intercanvis de matriu, els angles
del laboratori i els selectors dels gràfics. Els punts dels gràfics es poden
consultar amb ratolí, teclat i pantalla tàctil. En pantalles molt estretes,
els gràfics i les taules es poden desplaçar horitzontalment.

Per servir-la per HTTP, si tens Python instal·lat:

```powershell
python -m http.server 8000 --directory docs
```

Obre http://localhost:8000. Atura el servidor amb `Ctrl+C`.

## 2. Puja els fitxers al repositori

Des de la carpeta `mini_proj`, revisa els canvis i publica'ls:

```powershell
git status
git add docs/index.html docs/.nojekyll docs/site docs/PUBLICAR_WEB.md scripts/build_web_data.mjs scripts/check_web.mjs README.md
git diff --cached --stat
git commit -m "Afegeix web divulgativa interactiva de QAOA per al TSP"
git push origin main
```

La llista de `git add` només inclou els fitxers de la web i la seva documentació.
Si tens altres canvis preparats prèviament, revisa `git diff --cached` abans de
fer el commit. L’informe `docs/informe/informe.pdf` ja és part del projecte i
la web l’enllaça directament.

També pots fer el commit i el push des del panell **Source Control** de VS Code.

## 3. Activa GitHub Pages

1. Obre el repositori a GitHub.
2. Ves a **Settings → Pages**.
3. A **Build and deployment → Source**, selecciona **Deploy from a branch**.
4. Tria la branca **main**, la carpeta **/docs** i prem **Save**.
5. Espera que acabi el desplegament. Pots veure’l a **Actions** i després tornar
   a **Settings → Pages → Visit site**.

Amb el nom actual del repositori, l’adreça esperada és:

**https://joan-ss.github.io/qaoa-tsp-mixer-comparison/**

Aquesta adreça només estarà activa després d’haver pujat els fitxers i activat
Pages. No s’ha activat ni publicat automàticament durant la creació local.
Si canvies el nom del compte o del repositori, canviarà l’adreça.

Amb GitHub Free, el repositori ha de ser públic per utilitzar aquest sistema.
La publicació pot trigar fins a deu minuts, segons la documentació de GitHub.
El fitxer `docs/.nojekyll` indica que es publiquin els fitxers estàtics sense
processar-los amb Jekyll.

Documentació oficial:
- [Crear un lloc amb GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site).
- [Configurar la font de publicació](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## 4. Actualitzar-la

Canvia els textos a `docs/index.html`, l’estètica a `docs/site/styles.css` i
les interaccions a `docs/site/app.js`. El laboratori és a `docs/site/simulator.js`.

Si has regenerat els experiments, amb Node.js instal·lat executa:

```powershell
node scripts/build_web_data.mjs
node scripts/check_web.mjs
```

El primer script transforma els JSON originals en `docs/site/data.js` i
`docs/site/results.json`, sense repetir cap optimització. El segon comprova
els resultats del simulador web contra les 80 configuracions, les taules
editorials, els enllaços locals i la integritat dels fitxers. Revisa també els
paràgrafs de conclusions i les xifres de la capçalera si els resultats canvien.

Fes un nou commit i push: GitHub Pages actualitzarà la web amb els canvis.

## Fitxers i criteris

- `docs/index.html`: narrativa en català, fórmules, taules i enllaços.
- `docs/site/styles.css`: composició inspirada en Boa, amb text serif, controls
  sans, columna estreta i figures amples. Disseny adaptable i moviment reduït.
- `docs/site/app.js`: mapes, matrius, gràfics i controls.
- `docs/site/simulator.js`: vectors d’estat de nou qubits; mateixes convencions
  i ordre d’operacions que els simuladors Python del projecte.
- `docs/site/data.js` i `results.json`: dades derivades dels fitxers originals.
- `docs/site/fonts/`: fonts Source Serif 4 i Inter amb les seves llicències OFL.

La referència visual és [Boa](https://mserra0.github.io/boa-context-compression/).
S’han consultat el seu HTML i CSS per reproduir la tipografia, la paleta i les
proporcions. Els textos científics, diagrames, gràfics i codi interactiu d’aquesta
web són propis del projecte QAOA–TSP. No es presenta cap afiliació a Boa.

## Validació de la primera versió

S’ha comprovat la sintaxi JavaScript i la integritat de la web. El simulador
web reprodueix les energies, probabilitats i gaps de les 80 configuracions
desades amb tolerància 10⁻⁸. Les taules es contrasten amb les dades originals.

El navegador automatitzat no estava disponible durant la preparació: falta
la revisió visual en un navegador real, especialment de la disposició mòbil.
El codi i els fitxers estan preparats per a aquesta previsualització local.
