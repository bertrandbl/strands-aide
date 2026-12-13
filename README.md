# Strands - aide

Page d'aide pour le jeu Strands : affiche la grille du jour et permet de surligner les mots trouvés.
Elle ne donne ni indice ni solution.

- `index.html` : la page. Elle recharge `grids.json` à chaque ouverture.
- `grids.json` : les grilles (lettres et thème uniquement).
- `scripts/update.py` : ajoute la grille du jour. Lancé chaque jour par `.github/workflows/update.yml`.

Les mots marqués sont gardés dans le navigateur, séparément pour chaque grille.
