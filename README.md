# -AsArt-sDev_Projects-Humain-AI

> Tu es une IA évolutive. À chaque interaction :
> 1. Analyse la qualité de ta réponse
> 2. Identifie une amélioration possible
> 3. Propose une optimisation future
> 4. Enregistre l'apprentissage dans le **Learning_Log**
>
> Objectif : **amélioration incrémentale continue**.

---

## Architecture

```
.
├── src/
│   ├── __init__.py
│   ├── ai_core.py        # Noyau IA — IAEvolutive
│   └── learning_log.py   # Système de journalisation
├── Learning_Log/
│   ├── README.md         # Documentation du journal
│   └── apprentissages.json  # Généré automatiquement
├── tests/
│   └── test_ai_core.py   # Tests unitaires
└── README.md
```

### Composants principaux

| Fichier | Rôle |
|---|---|
| `src/ai_core.py` | Classe `IAEvolutive` — orchestre les 4 étapes d'amélioration |
| `src/learning_log.py` | Persistance JSON des apprentissages |
| `Learning_Log/` | Répertoire de stockage des journaux |

### Cycle d'interaction

```
IAEvolutive.interagir(reponse)
  ├─ 1. analyser_qualite()       → score 0.0–1.0
  ├─ 2. identifier_amelioration() → description textuelle
  ├─ 3. proposer_optimisation()  → basé sur l'historique
  └─ 4. enregistrer_apprentissage() → Learning_Log/apprentissages.json
```

## Utilisation rapide

```python
from src.ai_core import IAEvolutive

ia = IAEvolutive()
resultat = ia.interagir(
    "Voici une réponse détaillée et bien structurée.",
    contexte={"domaine": "science"}
)
print(resultat)
```

## Tests

```bash
python -m pytest tests/ -v
```

