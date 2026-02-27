from neo4j import GraphDatabase


driver = GraphDatabase.driver(
    "bolt://neo4j:7687",
    auth=("neo4j", "password")
)


def creer_session(conducteur_id, session_id):
    with driver.session() as s:
        s.run("""
        MERGE (c:Conducteur {id:$cid})
        MERGE (se:Session {id:$sid})
        MERGE (c)-[:PARTICIPE_A]->(se)
        """, cid=str(conducteur_id), sid=str(session_id))


def lier_evenements(session_id, events):
    with driver.session() as s:
        for e in events:
            s.run("""
            MATCH (se:Session {id:$sid})
            CREATE (ev:Evenement {
                type:$type,
                intensite:$int
            })
            MERGE (se)-[:GENERE]->(ev)
            """, sid=str(session_id), type=e["type"], int=e["intensite"])