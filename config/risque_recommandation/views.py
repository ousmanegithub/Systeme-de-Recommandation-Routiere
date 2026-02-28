"""
API Views pour les risques et recommandations.
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from services.ingestion.redis_writer import lire_score, lire_etat, lire_recommandation


@api_view(['GET'])
def score_risque_view(request, conducteur_id):
    """Récupère le score de risque temps réel d'un conducteur (depuis Redis)."""
    try:
        score = lire_score(conducteur_id)
        etat = lire_etat(conducteur_id)

        if score is None:
            return Response(
                {"error": "Aucun score trouvé pour ce conducteur"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response({
            "conducteur_id": conducteur_id,
            "score_risque": score,
            "etat_courant": etat,
        })
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def recommandation_view(request, conducteur_id):
    """Récupère la recommandation courante d'un conducteur (depuis Redis)."""
    try:
        rec = lire_recommandation(conducteur_id)

        if rec is None:
            return Response(
                {"error": "Aucune recommandation trouvée"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(rec)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
