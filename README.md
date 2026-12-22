# Les jeux de l'escargot 🐌

Petits jeux pour s'entraîner à la maison en grande section de maternelle. Sans compte, sans publicité, et jouable hors connexion une fois ouvert.

## Onglet Maths : la piste de l'escargot

Douze cases, une question par case. Chaque bonne réponse fait avancer l'escargot vers sa salade. Les consignes sont lues à voix haute.

| Niveau | Nombres | Réponses proposées |
| --- | --- | --- |
| Facile | jusqu'à 5 (suite des nombres jusqu'à 10) | 2 |
| Moyen | jusqu'à 10 (suite jusqu'à 20) | 3 |
| Difficile | jusqu'à 20 | 3 |
| Champion | jusqu'à 40, avec des suites de 2 en 2, 5 en 5 et 10 en 10 | 3 |

Douze types de questions : compter, lire un dé, trouver le bon groupe, comparer, nombre d'avant, nombre d'après, nombre qui manque, donner une quantité, compléter, ajouter, trouver l'addition, trouver la partie cachée.

Après une erreur, la bonne réponse est comptée à l'écran, puis l'escargot recule d'une case. Les réglages (en haut à droite) permettent de choisir « retour au départ » ou « reste sur sa case », de couper le son et de voir la réussite par notion. Tout reste sur l'appareil.

## Pour les développeurs

Un seul fichier `index.html`, sans framework ni compilation. Tester en local : `python3 -m http.server 8000`.

- Ajouter un type de question : une entrée dans `TYPES`.
- Ajouter un onglet : une entrée dans `ONGLETS`.
- À chaque modification publiée, augmenter le numéro de `CACHE` dans `sw.js`.

Police [Andika](https://software.sil.org/andika/), licence OFL (`fonts/OFL.txt`). Les dessins sont originaux.
