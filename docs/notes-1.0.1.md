# Notes de release — v1.0.1

## Résumé

Hotfix corrigeant les statistiques de distribution des notes.

## Correctif

- `distribution_stats` ignore désormais les notes non numériques, manquantes, infinies ou hors de l'intervalle [0, 20].

## Tests

- Ajout d'un test de non-régression (`tests/test_distribution_stats.py`) couvrant les notes hors barème et infinies.

## Vérification

- `VERSION` = `1.0.1`
- Tag Git : `v1.0.1`