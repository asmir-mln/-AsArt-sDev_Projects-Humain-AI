"""
AI Core — Noyau de l'IA évolutive.

À chaque interaction :
  1. Analyse la qualité de la réponse.
  2. Identifie une amélioration possible.
  3. Propose une optimisation future.
  4. Enregistre l'apprentissage dans le Learning_Log.

Objectif : amélioration incrémentale continue.
"""

import uuid
from typing import Any

from src.learning_log import enregistrer_apprentissage, recuperer_apprentissages, score_moyen


class IAEvolutive:
    """IA évolutive capable d'analyser ses propres réponses et de s'améliorer."""

    def __init__(self, nom: str = "AsArt-IA") -> None:
        self.nom = nom

    # ------------------------------------------------------------------
    # Étape 1 — Analyse de la qualité de la réponse
    # ------------------------------------------------------------------

    def analyser_qualite(self, reponse: str, contexte: dict[str, Any] | None = None) -> float:
        """
        Évalue la qualité d'une réponse sur une échelle de 0.0 à 1.0.

        Critères évalués (heuristiques de base) :
          - Longueur minimale (réponse non vide / non triviale).
          - Absence de répétitions excessives.
          - Présence d'un contenu structuré (si contexte fourni).

        Args:
            reponse: Texte de la réponse à évaluer.
            contexte: Dictionnaire optionnel contenant des méta-données.

        Returns:
            Score de qualité entre 0.0 (mauvais) et 1.0 (excellent).
        """
        if not reponse or not reponse.strip():
            return 0.0

        mots = reponse.split()
        score = 0.0

        # Critère 1 : longueur suffisante
        if len(mots) >= 10:
            score += 0.4
        elif len(mots) >= 3:
            score += 0.2

        # Critère 2 : diversité du vocabulaire
        ratio_diversite = len(set(mots)) / len(mots)
        score += 0.3 * ratio_diversite

        # Critère 3 : cohérence structurelle (ponctuation de fin)
        if reponse.strip()[-1] in (".", "!", "?", ":"):
            score += 0.2

        # Critère 4 : bonus contextuel
        if contexte and contexte.get("domaine"):
            score += 0.1

        return min(round(score, 4), 1.0)

    # ------------------------------------------------------------------
    # Étape 2 — Identification d'une amélioration possible
    # ------------------------------------------------------------------

    def identifier_amelioration(self, reponse: str, qualite_score: float) -> str:
        """
        Identifie une amélioration possible à partir du score de qualité.

        Args:
            reponse: Texte de la réponse analysée.
            qualite_score: Score calculé par `analyser_qualite`.

        Returns:
            Description textuelle de l'amélioration identifiée.
        """
        if qualite_score < 0.3:
            return "Réponse trop courte ou peu informative — enrichir le contenu."
        if qualite_score < 0.6:
            return "Vocabulaire répétitif ou structure insuffisante — diversifier et structurer."
        if qualite_score < 0.85:
            return "Bonne réponse mais manque de précision contextuelle — ajouter des détails."
        return "Réponse de haute qualité — maintenir ce niveau de précision."

    # ------------------------------------------------------------------
    # Étape 3 — Proposition d'optimisation future
    # ------------------------------------------------------------------

    def proposer_optimisation(self, historique: list[dict[str, Any]]) -> str:
        """
        Propose une optimisation basée sur l'historique des apprentissages.

        Args:
            historique: Derniers apprentissages récupérés depuis le Learning_Log.

        Returns:
            Proposition d'optimisation future.
        """
        if not historique:
            return "Accumuler davantage d'interactions pour affiner l'analyse qualité."

        scores = [e["qualite_score"] for e in historique]
        moyenne = sum(scores) / len(scores)
        tendance = scores[-1] - scores[0] if len(scores) > 1 else 0.0

        if tendance < -0.1:
            return "Tendance à la baisse détectée — revoir les critères d'évaluation de qualité."
        if moyenne < 0.5:
            return "Score moyen faible — améliorer la profondeur des réponses générées."
        if tendance > 0.1:
            return "Progression positive — continuer et affiner les heuristiques d'analyse."
        return "Performances stables — explorer de nouveaux critères d'évaluation."

    # ------------------------------------------------------------------
    # Orchestration principale
    # ------------------------------------------------------------------

    def interagir(self, reponse: str, contexte: dict[str, Any] | None = None) -> dict[str, Any]:
        """
        Traite une interaction complète : analyse, amélioration, optimisation, log.

        Args:
            reponse: Texte produit lors de cette interaction.
            contexte: Méta-données optionnelles (domaine, utilisateur, etc.).

        Returns:
            Dictionnaire contenant le résultat complet de l'interaction.
        """
        interaction_id = str(uuid.uuid4())

        # 1. Analyser la qualité
        qualite = self.analyser_qualite(reponse, contexte)

        # 2. Identifier l'amélioration
        amelioration = self.identifier_amelioration(reponse, qualite)

        # 3. Proposer une optimisation
        historique = recuperer_apprentissages(limite=10)
        optimisation = self.proposer_optimisation(historique)

        # 4. Enregistrer dans le Learning_Log
        entree = enregistrer_apprentissage(
            interaction_id=interaction_id,
            qualite_score=qualite,
            amelioration_identifiee=amelioration,
            optimisation_proposee=optimisation,
        )

        return {
            "interaction_id": interaction_id,
            "qualite_score": qualite,
            "score_moyen_global": score_moyen(),
            "amelioration_identifiee": amelioration,
            "optimisation_proposee": optimisation,
            "apprentissage_enregistre": entree,
        }
