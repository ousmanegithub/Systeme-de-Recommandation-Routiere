"""
Script de simulation complète d'une session de conduite.
Génère les données, les insère dans Cassandra, Neo4j et Redis,
puis lance l'analyse IA et produit une recommandation.
"""
import sys
import os

# Ajouter le répertoire racine au path pour les imports absolus
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from services.ingestion.generateurs import (
    generer_conducteur, generer_micro_evenements,
    generer_etat_emotionnel, generer_environnement
)
from services.ingestion.cassandra_writer import (
    inserer_conducteur, inserer_session,
    inserer_micro_evenements, inserer_etat_emotionnel,
    inserer_environnement, mettre_a_jour_score_session
)
from services.ingestion.neo4j_writer import (
    creer_conducteur, creer_session, lier_evenements, lier_risque
)
from services.ingestion.redis_writer import maj_score, maj_etat, maj_recommandation


def simuler_session(n_conducteurs=5, n_evenements=15):
    """Simule plusieurs sessions de conduite complètes."""
    print(f"=== Simulation de {n_conducteurs} conducteurs ===\n")

    for i in range(n_conducteurs):
        # 1. Générer un conducteur
        conducteur = generer_conducteur()
        conducteur_id = inserer_conducteur(conducteur)
        creer_conducteur(conducteur_id, conducteur)
        print(f"[{i+1}] Conducteur {conducteur_id} créé")

        # 2. Créer une session
        session_id = inserer_session(conducteur_id)
        creer_session(conducteur_id, session_id)
        print(f"    Session {session_id} créée")

        # 3. Générer et insérer les micro-événements
        evenements = generer_micro_evenements(n=n_evenements)
        inserer_micro_evenements(session_id, evenements)
        lier_evenements(session_id, evenements)
        print(f"    {len(evenements)} micro-événements insérés")

        # 4. Générer et insérer les états émotionnels
        etats = generer_etat_emotionnel(n=5)
        inserer_etat_emotionnel(session_id, etats)
        print(f"    {len(etats)} états émotionnels insérés")

        # 5. Générer et insérer l'environnement
        envs = generer_environnement(n=5)
        inserer_environnement(session_id, envs)
        print(f"    {len(envs)} conditions environnementales insérées")

        # 6. Calculer le score de risque via le moteur IA
        try:
            from systeme_ia.engine import calculer_score_risque, generer_recommandation

            score = calculer_score_risque(conducteur, evenements, etats, envs)
            recommandation = generer_recommandation(
                conducteur_id, session_id, score, evenements, etats, envs
            )

            # Sauvegarder dans Redis (temps réel)
            maj_score(conducteur_id, score["score_global"])

            etat_label = "normal"
            if score["score_global"] > 0.7:
                etat_label = "critique"
            elif score["score_global"] > 0.4:
                etat_label = "vigilance"

            maj_etat(conducteur_id, etat_label)
            maj_recommandation(conducteur_id, recommandation)

            # Sauvegarder dans Cassandra
            mettre_a_jour_score_session(session_id, score["score_global"])

            # Sauvegarder dans Neo4j
            lier_risque(session_id, score["score_global"], score["niveau"])

            print(f"    Score risque: {score['score_global']:.2f} ({score['niveau']})")
            print(f"    Recommandation: {recommandation['messages'][0] if recommandation['messages'] else 'RAS'}")

        except ImportError:
            print("    [WARN] Module IA non disponible, score aléatoire utilisé")
            import random
            score_val = round(random.uniform(0, 1), 2)
            maj_score(conducteur_id, score_val)
            mettre_a_jour_score_session(session_id, score_val)

        print()

    print("=== Simulation terminée ===")


if __name__ == '__main__':
    simuler_session()