# Couleurs des personnages

Dans le jeu, sélectionner la pastille arc-en-ciel. Survoler le nom d’une pièce pour la repérer en vert. Ce survol ne modifie jamais la sélection. Choisir une teinte ou saisir six chiffres hexadécimaux. Un champ vide conserve la matière originale. ↺ réinitialise un champ.

## Catalogue

Chaque entrée de looksHD associe quatre noms, quatre couleurs indicatives et les zones à modifier pour les pastilles prédéfinies. Le portrait assets/hd-CLE.webp est chargé à la demande. Les planches de marche gardent leur résolution native. hdArea identifie les matières et partsMap attribue les zones en regroupant les pixels voisins de la même surface à l’intérieur de chaque pose. Une couleur de contrôle est disponible par survol. Les masques calculés peuvent nécessiter des retouches si le dessin change.

Rodrak garde son portrait de 1254 × 1254 et sa palette p. Le contour de la nuque est défini dans rodExtremity. Pour les 65 autres personnages, les nouvelles palettes utilisent le préfixe q. Une ancienne palette p conserve son rendu sur le sprite original. L’ouverture de l’éditeur permet de repartir du dessin original pour créer les quatre nouvelles teintes. Ne pas convertir automatiquement les anciennes ombres en couleurs de pièces.

## Ajouter un personnage

1. Intégrer sa planche, ses rectangles et sa fiche CHARS. Sans réglage spécifique le jeu tente une détection automatique.
2. Pour un contrôle précis, exporter un masque PNG sans perte depuis les calques, aux mêmes dimensions que la planche préparée. Conserver chaque pose et le portrait. Nommer par exemple assets/perso-louve.mask.png pour assets/perso-louve.png.
3. Dans CHARS ajouter les propriétés suivantes en adaptant les noms.

```js
mask: 'rgb',
channels: ['Cape', 'Tenue', 'Bottes', 'Bijoux']
```

Les aplats rouge, vert, bleu et blanc indiquent les zones 1 à 4. Le noir et la transparence protègent les détails fixes. Éviter le lissage du masque. Vérifier le chargement en HTTP et actualiser SPR_V si une image existante change.

Pour intégrer aussi un portrait HD séparé, fournir assets/hd-CLE.webp, ajouter la fiche dans looksHD et définir les correspondances de matières dans hdArea pour le portrait et les poses. Le mode q utilise ces correspondances. Il ne lit pas les aplats de la planche p.

## Tests

Depuis la racine du site, lancer `node outils/couleurs/test.js`. Vérifier également en HTTP la face, le dos, le profil et les deux joueurs locaux. Choisir des teintes opposées sur les pièces voisines. Vérifier les contours sur fond clair et sombre. Les deux clients doivent utiliser la même version du jeu pour les nouvelles palettes.
