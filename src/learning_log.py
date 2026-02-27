"""
Learning_Log — Système de journalisation des apprentissages de l'IA.
Enregistre et récupère les apprentissages pour permettre une amélioration incrémentale continue.
"""

import json
import os
from datetime import datetime, timezone
from typing import Any


LOG_DIR = os.path.join(os.path.dirname(__file__), "..", "Learning_Log")
LOG_FILE = os.path.join(LOG_DIR, "apprentissages.json")


def _load_log() -> list[dict[str, Any]]:
    """Charge le journal d'apprentissage depuis le fichier JSON."""
    os.makedirs(LOG_DIR, exist_ok=True)
    if not os.path.exists(LOG_FILE):
        return []
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_log(entries: list[dict[str, Any]]) -> None:
    """Sauvegarde le journal d'apprentissage dans le fichier JSON."""
    os.makedirs(LOG_DIR, exist_ok=True)
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)


def enregistrer_apprentissage(
    interaction_id: str,
    qualite_score: float,
    amelioration_identifiee: str,
    optimisation_proposee: str,
) -> dict[str, Any]:
    """
    Enregistre un apprentissage dans le Learning_Log.

    Args:
        interaction_id: Identifiant unique de l'interaction.
        qualite_score: Score de qualité de la réponse (0.0 à 1.0).
        amelioration_identifiee: Description de l'amélioration identifiée.
        optimisation_proposee: Proposition d'optimisation future.

    Returns:
        L'entrée d'apprentissage enregistrée.
    """
    entry: dict[str, Any] = {
        "id": interaction_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "qualite_score": round(qualite_score, 4),
        "amelioration_identifiee": amelioration_identifiee,
        "optimisation_proposee": optimisation_proposee,
    }
    entries = _load_log()
    entries.append(entry)
    _save_log(entries)
    return entry


def recuperer_apprentissages(limite: int = 10) -> list[dict[str, Any]]:
    """
    Récupère les derniers apprentissages enregistrés.

    Args:
        limite: Nombre maximum d'entrées à retourner.

    Returns:
        Liste des apprentissages les plus récents.
    """
    entries = _load_log()
    return entries[-limite:]


def score_moyen() -> float:
    """
    Calcule le score de qualité moyen sur tous les apprentissages enregistrés.

    Returns:
        Score moyen (0.0 si aucun apprentissage enregistré).
    """
    entries = _load_log()
    if not entries:
        return 0.0
    return sum(e["qualite_score"] for e in entries) / len(entries)
