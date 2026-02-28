"""
API Views pour les conducteurs.
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from services.ingestion.cassandra_writer import inserer_conducteur, lire_conducteur
from services.ingestion.neo4j_writer import creer_conducteur
from services.ingestion.generateurs import generer_conducteur


@api_view(['GET'])
def liste_conducteur_random(request):
    """Génère un conducteur aléatoire (pour test)."""
    conducteur = generer_conducteur()
    return Response(conducteur)


@api_view(['POST'])
def creer_conducteur_view(request):
    """Crée un conducteur dans Cassandra et Neo4j."""
    try:
        conducteur = request.data
        if not conducteur:
            conducteur = generer_conducteur()

        cid = inserer_conducteur(conducteur)
        creer_conducteur(cid, conducteur)

        return Response(
            {"conducteur_id": str(cid), "status": "créé"},
            status=status.HTTP_201_CREATED
        )
    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def detail_conducteur(request, conducteur_id):
    """Récupère les détails d'un conducteur."""
    try:
        import uuid
        uid = uuid.UUID(conducteur_id)
        row = lire_conducteur(uid)
        if row:
            return Response(dict(row._asdict()))
        return Response(
            {"error": "Conducteur non trouvé"},
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
