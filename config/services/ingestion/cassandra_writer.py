from cassandra.cluster import Cluster
import uuid
from datetime import datetime

cluster = Cluster(["cassandra"])
session = cluster.connect("systeme_routier")


def inserer_conducteur(c):
    session.execute("""
    INSERT INTO conducteur (
        conducteur_id,
        temps_reaction,
        chronotype,
        sensibilite_stress,
        agressivite,
        propension_risque,
        variabilite_vitesse,
        tolerance_fatigue,
        age,
        experience_conduite,
        type_vehicule
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        c["id"],
        c["temps_reaction"],
        c["chronotype"],
        c["sensibilite_stress"],
        c["agressivite"],
        c["propension_risque"],
        c["variabilite_vitesse"],
        c["tolerance_fatigue"],
        c["age"],
        c["experience_conduite"],
        c["type_vehicule"]
    ))

    return c["id"]


def inserer_session(conducteur_id):
    session_id = uuid.uuid4()
    date = datetime.utcnow()

    session.execute("""
        INSERT INTO session_conduite (session_id, conducteur_id, date, score_risque)
        VALUES (%s, %s, %s, %s)
    """, (session_id, conducteur_id, date, 0.0))

    return session_id


def inserer_micro_evenements(session_id, events):
    for e in events:
        session.execute("""
        INSERT INTO micro_evenement (
            session_id,
            timestamp,
            type_evenement,
            intensite
        )
        VALUES (%s,%s,%s,%s)
        """, (
            session_id,
            e["timestamp"],
            e["type"],
            e["intensite"]
        ))