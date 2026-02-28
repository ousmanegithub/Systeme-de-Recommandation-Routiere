"""
API Views pour l'état émotionnel.
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from services.ingestion.cassandra_writer import inserer_etat_emotionnel, lire_etat_emotionnel
from services.ingestion.generateurs import generer_etat_emotionnel


@api_view(['POST'])
def ajouter_etat_emotionnel(request, session_id):
    """Ajoute des états émotionnels à une session."""
    try:
        import uuid
        sid = uuid.UUID(session_id)
        etats = request.data.get('etats', [])
        if not etats:
            etats = generer_etat_emotionnel()

        inserer_etat_emotionnel(sid, etats)

        return Response(
            {"session_id": session_id, "nb_etats": len(etats)},
            status=status.HTTP_201_CREATED
        )
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def lire_etat_emotionnel_view(request, session_id):
    """Récupère les états émotionnels d'une session."""
    try:
        import uuid
        sid = uuid.UUID(session_id)
        rows = lire_etat_emotionnel(sid)
        data = [dict(r._asdict()) for r in rows]
        return Response(data)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
