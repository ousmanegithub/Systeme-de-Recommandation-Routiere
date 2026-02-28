"""
API Views pour la dynamique de conduite.
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from services.ingestion.cassandra_writer import (
    inserer_session, inserer_micro_evenements, lire_micro_evenements
)
from services.ingestion.neo4j_writer import creer_session, lier_evenements
from services.ingestion.generateurs import generer_micro_evenements


@api_view(['POST'])
def creer_session_view(request, conducteur_id):
    """Crée une nouvelle session de conduite."""
    try:
        import uuid
        cid = uuid.UUID(conducteur_id)
        session_id = inserer_session(cid)
        creer_session(cid, session_id)

        return Response(
            {"session_id": str(session_id), "conducteur_id": conducteur_id},
            status=status.HTTP_201_CREATED
        )
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
def ajouter_evenements(request, session_id):
    """Ajoute des micro-événements à une session."""
    try:
        import uuid
        sid = uuid.UUID(session_id)
        events = request.data.get('evenements', [])
        if not events:
            events = generer_micro_evenements()

        inserer_micro_evenements(sid, events)
        lier_evenements(sid, events)

        return Response(
            {"session_id": session_id, "nb_evenements": len(events)},
            status=status.HTTP_201_CREATED
        )
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def lire_evenements_view(request, session_id):
    """Récupère les micro-événements d'une session."""
    try:
        import uuid
        sid = uuid.UUID(session_id)
        rows = lire_micro_evenements(sid)
        data = [dict(r._asdict()) for r in rows]
        return Response(data)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
