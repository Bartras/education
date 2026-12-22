# Les jeux de l'escargot 🐌

Petits jeux pour s'entraîner à la maison en grande section de maternelle. Sans compte, sans publicité, et jouable hors connexion une fois ouvert.

## Onglet Maths : la piste de l'escargot

Douze pierres sur le chemin, une question par pierre. Chaque bonne réponse fait avancer l'escargot vers sa salade. Les consignes sont lues à voix haute.

| Niveau | Nombres | Réponses proposées |
| --- | --- | --- |
| Facile | jusqu'à 5 (suite des nombres jusqu'à 10) | 2 |
| Moyen | jusqu'à 10 (suite jusqu'à 20) | 3 |
| Difficile | jusqu'à 20 | 3 |
| Champion | jusqu'à 40, avec des suites de 2 en 2, 5 en 5 et 10 en 10 | 3 |

Douze types de questions : compter, lire un dé, trouver le bon groupe, comparer, nombre d'avant, nombre d'après, nombre qui manque, donner une quantité, compléter, ajouter, trouver l'addition, trouver la partie cachée.

## Onglet Logique : la piste des malins

Dix types de questions : reconnaître une forme, retrouver l'ombre, trouver le même dessin, trouver l'intrus, continuer une suite, ranger par taille, reproduire une grille, compléter un tableau, suivre des indices, suivre un chemin fléché. Trois niveaux.

## Onglet Temps : la piste du temps

Neuf types de questions : moments de la journée, saisons, début et fin, jour d'après, jour d'avant, ranger une histoire, hier et demain, saison d'après, ranger les jours. Trois niveaux. Les réponses écrites sont lues à voix haute.

## Règles communes

Après une erreur, la bonne réponse est expliquée à l'écran, puis l'escargot recule d'une pierre. Les réglages (en haut à droite) permettent de choisir « retour au départ » ou « reste sur place », de couper le son et de voir la réussite par notion. Tout reste sur l'appareil.

## Pour les développeurs

Un seul fichier `index.html`, sans framework ni compilation. Tester en local : `python3 -m http.server 8000`.

- Ajouter un type de question : une entrée dans `MATHS`, `LOGIQUE` ou `TEMPS`.
- Ajouter un onglet : une entrée dans `JEUX`.
- À chaque modification publiée, augmenter le numéro de `CACHE` dans `sw.js`.

- Nouvelle phrase : relancer `outils/phrases.js` puis `outils/voix.py`. Sans enregistrement, la voix de l'appareil prend le relais.

Voix de synthèse : [Piper](https://github.com/rhasspy/piper), voix « siwis » issue du corpus [SIWIS](https://datashare.ed.ac.uk/handle/10283/2353) (CC BY 4.0), rendue plus aiguë.

Police [Andika](https://software.sil.org/andika/), licence OFL (`fonts/OFL.txt`). Les dessins sont originaux.
