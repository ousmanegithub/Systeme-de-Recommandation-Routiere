import os
import time
from cassandra.cluster import Cluster
from cassandra import ConsistencyLevel

CASSANDRA_HOST = os.getenv('CASSANDRA_HOST', 'cassandra')
CQL_FILE = os.path.join(os.path.dirname(__file__), 'init.cql')


def init_cassandra(max_retries=10, delay=10):
    """Initialise le keyspace et les tables Cassandra."""
    for attempt in range(max_retries):
        try:
            cluster = Cluster([CASSANDRA_HOST])
            session = cluster.connect()
            print(f"[Cassandra] Connecté (tentative {attempt + 1})")

            with open(CQL_FILE) as f:
                for query in f.read().split(";"):
                    q = query.strip()
                    if q:
                        session.execute(q)

            print("[Cassandra] Initialisation terminée.")
            return session
        except Exception as e:
            print(f"[Cassandra] Tentative {attempt + 1}/{max_retries} échouée : {e}")
            time.sleep(delay)

    raise ConnectionError("Impossible de se connecter à Cassandra.")


if __name__ == '__main__':
    init_cassandra()