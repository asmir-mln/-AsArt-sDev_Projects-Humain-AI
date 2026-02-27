"""Tests unitaires pour le noyau IA (IAEvolutive) et le Learning_Log."""

import json
import os
import tempfile
import unittest
from unittest.mock import patch

from src.ai_core import IAEvolutive
import src.learning_log as ll


class TestAnalyserQualite(unittest.TestCase):
    def setUp(self):
        self.ia = IAEvolutive()

    def test_reponse_vide_score_zero(self):
        self.assertEqual(self.ia.analyser_qualite(""), 0.0)
        self.assertEqual(self.ia.analyser_qualite("   "), 0.0)

    def test_reponse_courte_score_faible(self):
        score = self.ia.analyser_qualite("Bonjour.")
        self.assertGreater(score, 0.0)
        self.assertLessEqual(score, 0.5)

    def test_reponse_longue_score_eleve(self):
        reponse = "Cette réponse est détaillée et contient suffisamment d'informations pour obtenir un bon score."
        score = self.ia.analyser_qualite(reponse)
        self.assertGreaterEqual(score, 0.5)

    def test_score_entre_0_et_1(self):
        for texte in ["ok", "Voici une très longue réponse avec beaucoup de mots différents.", "?"]:
            score = self.ia.analyser_qualite(texte)
            self.assertGreaterEqual(score, 0.0)
            self.assertLessEqual(score, 1.0)

    def test_contexte_avec_domaine_augmente_score(self):
        reponse = "Cette réponse est complète et bien structurée avec du contenu."
        score_sans = self.ia.analyser_qualite(reponse)
        score_avec = self.ia.analyser_qualite(reponse, contexte={"domaine": "science"})
        self.assertGreaterEqual(score_avec, score_sans)


class TestIdentifierAmelioration(unittest.TestCase):
    def setUp(self):
        self.ia = IAEvolutive()

    def test_score_faible_message_enrichir(self):
        msg = self.ia.identifier_amelioration("court", 0.1)
        self.assertIn("enrichir", msg.lower())

    def test_score_moyen_message_structurer(self):
        msg = self.ia.identifier_amelioration("réponse moyenne répétitive répétitive", 0.45)
        self.assertIn("structurer", msg.lower())

    def test_score_bon_message_precision(self):
        msg = self.ia.identifier_amelioration("bonne réponse", 0.7)
        self.assertIn("précision", msg.lower())

    def test_score_excellent_message_maintenir(self):
        msg = self.ia.identifier_amelioration("excellente réponse", 0.95)
        self.assertIn("maintenir", msg.lower())


class TestProposerOptimisation(unittest.TestCase):
    def setUp(self):
        self.ia = IAEvolutive()

    def test_historique_vide(self):
        msg = self.ia.proposer_optimisation([])
        self.assertIsInstance(msg, str)
        self.assertGreater(len(msg), 0)

    def test_tendance_baisse(self):
        historique = [
            {"qualite_score": 0.9},
            {"qualite_score": 0.5},
            {"qualite_score": 0.3},
        ]
        msg = self.ia.proposer_optimisation(historique)
        self.assertIn("baisse", msg.lower())

    def test_tendance_hausse(self):
        historique = [
            {"qualite_score": 0.3},
            {"qualite_score": 0.6},
            {"qualite_score": 0.8},
        ]
        msg = self.ia.proposer_optimisation(historique)
        self.assertIn("progression", msg.lower())


class TestLearningLog(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._original_log_file = ll.LOG_FILE
        self._original_log_dir = ll.LOG_DIR
        ll.LOG_DIR = self._tmp.name
        ll.LOG_FILE = os.path.join(self._tmp.name, "apprentissages.json")

    def tearDown(self):
        ll.LOG_DIR = self._original_log_dir
        ll.LOG_FILE = self._original_log_file
        self._tmp.cleanup()

    def test_enregistrer_et_recuperer(self):
        ll.enregistrer_apprentissage("id-1", 0.75, "amélioration A", "optimisation X")
        entries = ll.recuperer_apprentissages()
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["id"], "id-1")
        self.assertAlmostEqual(entries[0]["qualite_score"], 0.75)

    def test_score_moyen(self):
        ll.enregistrer_apprentissage("id-1", 0.5, "a", "b")
        ll.enregistrer_apprentissage("id-2", 1.0, "c", "d")
        self.assertAlmostEqual(ll.score_moyen(), 0.75)

    def test_score_moyen_sans_entrees(self):
        self.assertEqual(ll.score_moyen(), 0.0)

    def test_limite_recuperer(self):
        for i in range(15):
            ll.enregistrer_apprentissage(f"id-{i}", 0.5, "a", "b")
        entries = ll.recuperer_apprentissages(limite=5)
        self.assertEqual(len(entries), 5)


class TestInteragir(unittest.TestCase):
    def setUp(self):
        self.ia = IAEvolutive()
        self._tmp = tempfile.TemporaryDirectory()
        self._original_log_file = ll.LOG_FILE
        self._original_log_dir = ll.LOG_DIR
        ll.LOG_DIR = self._tmp.name
        ll.LOG_FILE = os.path.join(self._tmp.name, "apprentissages.json")

    def tearDown(self):
        ll.LOG_DIR = self._original_log_dir
        ll.LOG_FILE = self._original_log_file
        self._tmp.cleanup()

    def test_retour_complet(self):
        reponse = "Voici une réponse complète et bien formulée pour tester le système."
        resultat = self.ia.interagir(reponse)
        self.assertIn("interaction_id", resultat)
        self.assertIn("qualite_score", resultat)
        self.assertIn("amelioration_identifiee", resultat)
        self.assertIn("optimisation_proposee", resultat)
        self.assertIn("apprentissage_enregistre", resultat)
        self.assertIn("score_moyen_global", resultat)

    def test_apprentissage_persiste(self):
        self.ia.interagir("Première interaction bien détaillée et précise.")
        self.ia.interagir("Deuxième interaction également riche en contenu.")
        entries = ll.recuperer_apprentissages()
        self.assertEqual(len(entries), 2)


if __name__ == "__main__":
    unittest.main()
