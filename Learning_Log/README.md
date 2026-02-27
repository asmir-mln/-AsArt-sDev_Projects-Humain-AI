# Learning_Log — Journal des apprentissages de l'IA

Ce répertoire contient les fichiers de journalisation générés automatiquement
par le système `IAEvolutive` à chaque interaction.

## Fichier principal

- **`apprentissages.json`** — JSON Lines contenant l'historique complet des
  apprentissages, avec pour chaque entrée :
  - `id` : identifiant UUID de l'interaction
  - `timestamp` : horodatage UTC de l'enregistrement
  - `qualite_score` : score de qualité calculé (0.0 – 1.0)
  - `amelioration_identifiee` : description de l'amélioration détectée
  - `optimisation_proposee` : proposition d'optimisation future

Ce fichier est créé automatiquement à la première interaction et mis à jour
à chaque appel à `IAEvolutive.interagir()`.
