# Planches de persos

Scripts à lancer depuis la racine du dépôt. Les planches envoyées par le joueur (1024 × 1024) sont lues dans le dossier `PLANCHES` (par défaut `/mnt/user-data/uploads/`), sous le nom `<id>-image.png`.

1. `buildN.py` : découpe et détourage d'un lot (liste `CH` = clé du perso + id du fichier). Écrit `outils/persos/vN/metaN.pkl` (dossier à créer, non gardé dans le dépôt).
2. `atlas_walk.py N` : planche `assets/perso-<clé>.png` + `outils/persos/vN/rectsN.json` (haut et bas : 2 premiers pas seulement). Fusionner ensuite le JSON dans `CHAR_RECTS` de jeu.html et **changer `SPR_V`** si des planches existantes sont refaites.
3. `unl8.py` / `unlshop.py` (+ `shoptiers.py`) : images de déblocage `assets/unlock-<clé>.jpg`.
4. `unl_atlas.py <clé> [r,g,b du centre] [r,g,b du bord]` : image de déblocage faite depuis la planche du jeu (pose « big » de `CHAR_RECTS`), quand la planche d'origine n'est plus là (ex. Ombrax, ancien Faucheur, campagne 3).

Couleurs de perso : voir `outils/couleurs/`.
5. `mirror_legs.py <clé>:<pose> …` : quand toutes les images de marche d'une direction ont la même jambe en avant, ajoute une image aux jambes retournées et fait alterner la marche (Rapace bas, Grizzli bas et haut, Astral bas, 2026-12-14). Changer `SPR_V` ensuite.
6. `cours.py [clé …]` : course du perso sur l'accueil n° 2 (`assets/cours-<clé>.webp` : 3 images de marche de face agrandies 4 fois ; 4 images pour Klownzo, Mimo et Brasimir). À relancer quand la planche d'un perso est refaite ou qu'un perso est ajouté, et changer le « -2 » après `SPR_V` dans `h2Run` si les images changent ; sans ce fichier, le jeu agrandit simplement sa planche.
