"""
Module d'écriture vers Neo4j.
Crée les nœuds et relations : Conducteur, Session, Evenement, Zone, Risque.
"""
from bases.neo4j.client import get_driver

_driver = None


def _get_driver():
    global _driver
    if _driver is None:
        _driver = get_driver()
    return _driver


def creer_conducteur(conducteur_id, profil=None):
    """Crée ou met à jour un nœud Conducteur."""
    with _get_driver().session() as s:
        props = {"id": str(conducteur_id)}
        if profil:
            props.update({
                "age": profil.get("age", 0),
                "type_vehicule": profil.get("type_vehicule", ""),
                "propension_risque": profil.get("propension_risque", 0.0),
            })
        s.run("""
        MERGE (c:Conducteur {id: $id})
        SET c += $props
        """, id=str(conducteur_id), props=props)


def creer_session(conducteur_id, session_id):
    """Crée un nœud Session et le lie au Conducteur."""
    with _get_driver().session() as s:
        s.run("""
        MERGE (c:Conducteur {id: $cid})
        MERGE (se:Session {id: $sid})
        MERGE (c)-[:PARTICIPE_A]->(se)
        """, cid=str(conducteur_id), sid=str(session_id))


def lier_evenements(session_id, events):
    """Lie des événements à une session dans le graphe."""
    with _get_driver().session() as s:
        for e in events:
            s.run("""
            MATCH (se:Session {id: $sid})
            CREATE (ev:Evenement {
                type: $type,
                intensite: $intensite
            })
            MERGE (se)-[:GENERE]->(ev)
            """, sid=str(session_id), type=e["type"], intensite=e["intensite"])


def creer_zone(zone_id, type_route, danger_base=0.0):
    """Crée un nœud Zone géographique."""
    with _get_driver().session() as s:
        s.run("""
        MERGE (z:Zone {id: $zid})
        SET z.type_route = $type_route, z.danger_base = $danger
        """, zid=str(zone_id), type_route=type_route, danger=danger_base)


def lier_session_zone(session_id, zone_id):
    """Lie une session à une zone géographique."""
    with _get_driver().session() as s:
        s.run("""
        MATCH (se:Session {id: $sid})
        MATCH (z:Zone {id: $zid})
        MERGE (se)-[:SE_DEROULE_DANS]->(z)
        """, sid=str(session_id), zid=str(zone_id))


def lier_risque(session_id, score_risque, niveau):
    """Crée un nœud Risque et le lie à une session."""
    with _get_driver().session() as s:
        s.run("""
        MATCH (se:Session {id: $sid})
        CREATE (r:Risque {
            score: $score,
            niveau: $niveau
        })
        MERGE (se)-[:A_RISQUE]->(r)
        """, sid=str(session_id), score=score_risque, niveau=niveau)


def obtenir_historique_conducteur(conducteur_id):
    """Récupère l'historique d'un conducteur depuis le graphe."""
    with _get_driver().session() as s:
        result = s.run("""
        MATCH (c:Conducteur {id: $cid})-[:PARTICIPE_A]->(se:Session)
        OPTIONAL MATCH (se)-[:GENERE]->(ev:Evenement)
        OPTIONAL MATCH (se)-[:A_RISQUE]->(r:Risque)
        RETURN se.id AS session_id,
               collect(DISTINCT ev.type) AS types_evenements,
               avg(ev.intensite) AS intensite_moyenne,
               r.score AS score_risque
        ORDER BY se.id
        """, cid=str(conducteur_id))
        return [dict(record) for record in result]