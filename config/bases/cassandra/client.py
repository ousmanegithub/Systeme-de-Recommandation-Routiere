import os
from cassandra.cluster import Cluster

CASSANDRA_HOST = os.getenv('CASSANDRA_HOST', 'cassandra')
KEYSPACE = 'systeme_routier'


def get_session():
    """Retourne une session Cassandra connectée au keyspace."""
    cluster = Cluster([CASSANDRA_HOST])
    session = cluster.connect()
    session.set_keyspace(KEYSPACE)
    return session