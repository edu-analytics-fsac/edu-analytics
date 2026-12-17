# Changelog

## [1.0.1]

### Fixed

- `distribution_stats` ignore désormais les notes non numériques, manquantes, infinies ou hors de l'intervalle [0, 20].
- Ajout d'un test de non-régression couvrant les notes hors barème et infinies (`tests/test_distribution_stats.py`).

## [1.0.0]

### Added

- Import et validation des fichiers CSV étudiants.
- Contrôles de qualité des données.
- Moyennes par étudiant et par matière.
- Classement des étudiants avec gestion des ex aequo.
- Statistiques de distribution des notes.
- Génération d'un rapport HTML.
- Calcul du taux de réussite, contribution externe de l'équipe E6 (`abderrahmanekheir`).

### Fixed

- Validation des colonnes obligatoires à l'import.
- Arrondi des moyennes à deux décimales.
- Gestion des jeux de données vides et des valeurs invalides.
- Échappement des caractères spéciaux dans le rapport HTML.
