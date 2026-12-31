# Couleurs des personnages

Dans le jeu, sélectionner la pastille arc-en-ciel, régler les couleurs et appliquer. Chaque champ vide garde le réglage automatique. Le bouton ↺ réinitialise un champ. Les préréglages numériques restent compatibles. Chaque joueur local peut rappeler sa dernière palette personnelle.

## Ajouter un personnage

1. Intégrer la planche, les rectangles des poses et la fiche CHARS comme pour les autres personnages. Le jeu propose des teintes automatiques lorsque la clé est nouvelle. Vérifier les zones détectées sur toutes les poses.
2. Pour contrôler exactement les zones, exporter un masque PNG sans perte à partir des calques du dessin. Garder la taille de la planche préparée, le cadrage et chaque pose, portrait compris. Utiliser le même nom avec le suffixe .mask.png, par exemple assets/perso-louve.mask.png pour assets/perso-louve.png.
3. Dans la fiche CHARS, ajouter les propriétés suivantes en adaptant les quatre libellés.

```js
mask: 'rgb',
channels: ['Cape', 'Tenue', 'Bottes', 'Bijoux']
```

| Aplat du masque | Effet |
| --- | --- |
| Rouge #ff0000 | Zone 1 |
| Vert #00ff00 | Zone 2 |
| Bleu #0000ff | Zone 3 |
| Blanc #ffffff | Zone 4 |
| Noir ou transparent | Original conservé |

Utiliser des aplats opaques sans lissage. Les ombres et les reflets proviennent de la planche originale. Laisser les contours et les zones fixes transparents. Vérifier le chargement du masque dans la console du navigateur. En cas de fichier absent ou de dimensions incorrectes, le jeu tente la détection automatique. Actualiser SPR_V si une image déjà publiée change.

## Vérification

Depuis la racine du site, lancer `node outils/couleurs/test.js`. Tester en HTTP, y compris la vue de dos, le profil et les deux joueurs locaux. Appliquer une couleur très vive à une zone à la fois pour repérer les oublis. Vérifier aussi les contours sur fond clair et sombre.

Les personnages historiques utilisent les masques existants avec teinte, dégradé si pertinent, ombres et reflets. Rodrak a un traitement spécifique pour la planche et le portrait HD. Son portrait utilise des coordonnées propres au dessin de 1254 × 1254 pixels.

Le champ cvar et la case 7 des cosmétiques acceptent un numéro de tenue ou la lettre p suivie de quatre groupes de six chiffres hexadécimaux minuscules. Six tirets indiquent un champ automatique. La valeur 0 rétablit l’original. Les deux clients doivent utiliser une version compatible pour voir les couleurs libres.
