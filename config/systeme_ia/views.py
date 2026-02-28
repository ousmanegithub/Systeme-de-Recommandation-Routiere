"""
API Views pour le système IA.
Endpoints d'analyse et de simulation complète.
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from systeme_ia.engine import (
    analyser_comportement, analyser_sentiment,
    analyser_environnement, calculer_score_risque,
    generer_recommandation
)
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


@api_view(['POST'])
def analyser_session_complete(request):
    """
    Simule et analyse une session complète.
    Génère les données, calcule le risque et produit une recommandation.
    """
    try:
        # Générer les données
        conducteur = request.data.get('conducteur') or generer_conducteur()
        evenements = request.data.get('evenements') or generer_micro_evenements()
        etats = request.data.get('etats') or generer_etat_emotionnel()
        envs = request.data.get('environnement') or generer_environnement()

        # Insérer dans Cassandra
        conducteur_id = inserer_conducteur(conducteur)
        session_id = inserer_session(conducteur_id)
        inserer_micro_evenements(session_id, evenements)
        inserer_etat_emotionnel(session_id, etats)
        inserer_environnement(session_id, envs)

        # Insérer dans Neo4j
        creer_conducteur(conducteur_id, conducteur)
        creer_session(conducteur_id, session_id)
        lier_evenements(session_id, evenements)

        # Analyse IA
        score = calculer_score_risque(conducteur, evenements, etats, envs)
        recommandation = generer_recommandation(
            conducteur_id, session_id, score, evenements, etats, envs
        )

        # Sauvegarder dans Redis
        maj_score(conducteur_id, score["score_global"])
        etat_label = "critique" if score["score_global"] > 0.7 else (
            "vigilance" if score["score_global"] > 0.4 else "normal"
        )
        maj_etat(conducteur_id, etat_label)
        maj_recommandation(conducteur_id, recommandation)

        # Mettre à jour Cassandra et Neo4j
        mettre_a_jour_score_session(session_id, score["score_global"])
        lier_risque(session_id, score["score_global"], score["niveau"])

        return Response({
            "conducteur_id": str(conducteur_id),
            "session_id": str(session_id),
            "score": score,
            "recommandation": recommandation,
        }, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
def analyser_comportement_view(request):
    """Analyse comportementale seule (sans persistance)."""
    evenements = request.data.get('evenements') or generer_micro_evenements()
    result = analyser_comportement(evenements)
    return Response(result)


@api_view(['POST'])
def analyser_sentiment_view(request):
    """Analyse émotionnelle seule (sans persistance)."""
    etats = request.data.get('etats') or generer_etat_emotionnel()
    result = analyser_sentiment(etats)
    return Response(result)


@api_view(['POST'])
def analyser_environnement_view(request):
    """Analyse environnementale seule (sans persistance)."""
    envs = request.data.get('environnement') or generer_environnement()
    result = analyser_environnement(envs)
    return Response(result)
