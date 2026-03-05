import os
import logging

logger = logging.getLogger(__name__)

CASSANDRA_HOST = os.getenv('CASSANDRA_HOST', 'cassandra')
KEYSPACE = 'systeme_routier'


def get_session():
    """Retourne une session Cassandra connectée au keyspace."""
    try:
        from cassandra.cluster import Cluster
    except ImportError:
        logger.warning("cassandra-driver non installé — Cassandra indisponible.")
        raise RuntimeError(
            "Le driver Cassandra n'est pas installé. "
            "Installez cassandra-driver ou lancez via Docker."
        )
    cluster = Cluster([CASSANDRA_HOST])
    session = cluster.connect()
    session.set_keyspace(KEYSPACE)
    return session