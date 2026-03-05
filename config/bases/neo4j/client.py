import os
import logging

logger = logging.getLogger(__name__)

NEO4J_URI = os.getenv('NEO4J_URI', 'bolt://neo4j:7687')
NEO4J_USER = os.getenv('NEO4J_USER', 'neo4j')
NEO4J_PASSWORD = os.getenv('NEO4J_PASSWORD', 'password')


def get_driver():
    """Retourne un driver Neo4j."""
    try:
        from neo4j import GraphDatabase
    except ImportError:
        logger.warning("neo4j driver non installé — Neo4j indisponible.")
        raise RuntimeError(
            "Le driver Neo4j n'est pas installé. "
            "Installez neo4j ou lancez via Docker."
        )
    return GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))