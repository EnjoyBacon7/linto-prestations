# LinTO : prestations

Guide de prestation pour sous-titrer une conférence avec LinTO (matériel et logiciels, branchements,
préparation la veille, jour J, dépannage, secours, fiche prestation).

- Source éditable : [`src/guide.md`](src/guide.md) (Markdown)
- PDF généré : [`dist/guide-conference-linto.pdf`](dist/guide-conference-linto.pdf)

## Modifier le guide

1. Éditer `src/guide.md`. En plus du Markdown habituel :
   - encadré : `::: note` … `:::` ;
   - `{.page}` après un titre `#` : commence une nouvelle page ;
   - check-lists imprimables : bloc `::: checklist` contenant des `- [ ] …` ;
   - largeur des colonnes d'un tableau : proportionnelle au nombre de tirets de la ligne `|---|---|`.
2. Schémas : `src/diagrams/*.svg`, produits par `python3 src/diagrams/generate.py`. Modifier le
   script et le relancer (il écrase les SVG), ou retoucher un SVG directement sans relancer.
3. Mise en page (A4, couleurs LinTO, couverture, pied de page) : `src/style.css` et `src/template.html`.
4. Titre, sous-titre, version et date : en-tête YAML en haut de `src/guide.md`.

## Générer le PDF

Prérequis : [pandoc](https://pandoc.org) 3+ et Google Chrome (ou Chromium).

```bash
./build.sh            # → dist/guide-conference-linto.pdf
CHROME=/chemin/vers/chromium ./build.sh   # si Chrome n'est pas trouvé
```

Penser à regénérer et commiter le PDF avec chaque modification du guide.
