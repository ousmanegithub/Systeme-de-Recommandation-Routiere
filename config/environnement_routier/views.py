"""
API Views pour l'environnement routier.
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from services.ingestion.cassandra_writer import inserer_environnement, lire_environnement
from services.ingestion.generateurs import generer_environnement


@api_view(['POST'])
def ajouter_environnement(request, session_id):
    """Ajoute des conditions environnementales à une session."""
    try:
        import uuid
        sid = uuid.UUID(session_id)
        envs = request.data.get('conditions', [])
        if not envs:
            envs = generer_environnement()

        inserer_environnement(sid, envs)

        return Response(
            {"session_id": session_id, "nb_conditions": len(envs)},
            status=status.HTTP_201_CREATED
        )
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def lire_environnement_view(request, session_id):
    """Récupère les conditions environnementales d'une session."""
    try:
        import uuid
        sid = uuid.UUID(session_id)
        rows = lire_environnement(sid)
        data = [dict(r._asdict()) for r in rows]
        return Response(data)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
