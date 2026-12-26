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

Onze types de questions : compter, lire un dé, trouver le bon groupe, comparer, nombre d'avant, nombre d'après, nombre qui manque, compléter, ajouter, trouver l'addition, trouver la partie cachée.

## Onglet Logique : la piste des malins

Dix types de questions : reconnaître une forme, retrouver l'ombre, trouver le même dessin, trouver l'intrus, continuer une suite, ranger par taille, reproduire une grille, compléter un tableau, suivre des indices, suivre un chemin fléché. Trois niveaux.

## Onglet Temps : la piste du temps

Neuf types de questions : moments de la journée, saisons, début et fin, jour d'après, jour d'avant, suite d'une histoire, hier et demain, saison d'après, jour entre deux autres. Trois niveaux. Les réponses écrites sont lues à voix haute.

## Règles communes

Chaque question se répond en un seul appui sur une réponse : pas de glisser, de numérotation ni de bouton « J'ai fini ».

Après une erreur, la bonne réponse est expliquée à l'écran, puis l'escargot recule d'une pierre. Les réglages (en haut à droite) permettent de choisir « retour au départ » ou « reste sur place », de couper le son et de voir la réussite par notion. À l'ouverture, on choisit le profil enfant ou parent : chacun a son bilan.

Le bilan reste sur l'appareil, sauf si le partage est activé dans les réglages : il est alors rangé dans un gist secret du compte GitHub de la famille. Le code d'accès (jeton limité aux gists) est saisi sur chaque appareil et ne doit jamais être mis dans ce dépôt public.

### Historique détaillé

Chaque réponse est aussi notée en détail (question, choix proposés, réponse choisie, bonne réponse, niveau, temps). Avec le partage activé, ces lignes rejoignent le même gist, dans des fichiers `historique-MOIS-APPAREIL-N.json` dont l'en-tête `colonnes` décrit le contenu. « Effacer ce bilan » n'efface pas ces lignes : pour une analyse, ignorer celles dont l'instant précède `profils.<profil>.efface` dans `escargot-bilan.json`.

### Voix enregistrées par la famille

« Enregistrer les voix », sur l'écran « Qui joue ? », permet de dire soi-même les textes du jeu, en 188 morceaux réutilisables. Les prises restent sur l'appareil. Le bouton d'envoi les copie dans un gist secret, puis `outils/publier_voix.py` les ajoute au site dans `voix/perso/`. Un texte dont il manque un morceau garde la voix de synthèse.

## Pour les développeurs

Un seul fichier `index.html`, sans framework ni compilation. Tester en local : `python3 -m http.server 8000`.

- Ajouter un type de question : une entrée dans `MATHS`, `LOGIQUE` ou `TEMPS`.
- Ajouter un onglet : une entrée dans `JEUX`.
- À chaque modification publiée, augmenter le numéro de `CACHE` dans `sw.js`.

- Nouvelle phrase : relancer `outils/phrases.js` puis `outils/voix.py`. Sans enregistrement, la voix de l'appareil prend le relais.

Voix de synthèse : [Supertonic 3](https://github.com/supertone-inc/supertonic) (code MIT, modèle OpenRAIL-M), voix n° 1. Chaque phrase est vérifiée par transcription automatique.

Police [Andika](https://software.sil.org/andika/), licence OFL (`fonts/OFL.txt`). Les dessins sont originaux.
