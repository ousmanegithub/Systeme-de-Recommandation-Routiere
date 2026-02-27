from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    "bolt://neo4j:7687",
    auth=("neo4j","password")
)

with driver.session() as session:
    session.run(open("bases/neo4j/init.cypher").read())