# LinTO : prestations

Guide de prestation pour sous-titrer une conférence avec LinTO (ATEM Mini Pro, LinTO Live, secours
sans LinTO Live, préparation de la transcription et jour J).

- Source éditable : [`src/guide.md`](src/guide.md) (Markdown)
- PDF généré : [`dist/guide-conference-linto.pdf`](dist/guide-conference-linto.pdf)

## Modifier le guide

1. Éditer `src/guide.md`. En plus du Markdown habituel :
   - encadrés : `::: note` … `:::` (information) et `::: warning` … `:::` (attention) ;
   - check-lists imprimables : bloc `::: checklist` contenant des `- [ ] …` ;
   - largeur des colonnes d'un tableau : proportionnelle au nombre de tirets de la ligne `|---|---|`.
2. Schémas : `src/diagrams/*.svg`, éditables dans un éditeur de texte, Inkscape ou Figma.
   `nominal.svg` et `secours-atem.svg` sont écrits à la main ; les schémas de branchements
   (`branchements-*.svg`) et de logiciels (`logiciel-*.svg`) sont produits par
   `python3 src/diagrams/generate.py` : modifier le script et le relancer (il écrase ces SVG),
   ou retoucher le SVG directement sans relancer le script.
3. Mise en page (A4, couleurs, couverture, pied de page) : `src/style.css` et `src/template.html`.
4. Titre, sous-titre, version et date : en-tête YAML en haut de `src/guide.md`.

## Générer le PDF

Prérequis : [pandoc](https://pandoc.org) 3+ et Google Chrome (ou Chromium).

```bash
./build.sh            # → dist/guide-conference-linto.pdf
CHROME=/chemin/vers/chromium ./build.sh   # si Chrome n'est pas trouvé
```

Penser à regénérer et commiter le PDF avec chaque modification du guide.
