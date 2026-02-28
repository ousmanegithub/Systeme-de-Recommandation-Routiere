import os
import time
from neo4j import GraphDatabase

NEO4J_URI = os.getenv('NEO4J_URI', 'bolt://neo4j:7687')
NEO4J_USER = os.getenv('NEO4J_USER', 'neo4j')
NEO4J_PASSWORD = os.getenv('NEO4J_PASSWORD', 'password')
CYPHER_FILE = os.path.join(os.path.dirname(__file__), 'init.cypher')


def init_neo4j(max_retries=10, delay=10):
    """Initialise les contraintes et index Neo4j."""
    for attempt in range(max_retries):
        try:
            driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
            with driver.session() as session:
                with open(CYPHER_FILE) as f:
                    for statement in f.read().split(";"):
                        s = statement.strip()
                        if s:
                            session.run(s)
            print(f"[Neo4j] Initialisation terminée (tentative {attempt + 1}).")
            return driver
        except Exception as e:
            print(f"[Neo4j] Tentative {attempt + 1}/{max_retries} échouée : {e}")
            time.sleep(delay)

    raise ConnectionError("Impossible de se connecter à Neo4j.")


if __name__ == '__main__':
    init_neo4j()