"""
Module d'écriture vers Cassandra.
Insère les données de conducteurs, sessions, micro-événements,
états émotionnels et conditions environnementales.
"""
import uuid
from datetime import datetime
from bases.cassandra.client import get_session

# Connexion lazy (initialisée au premier appel)
_session = None


def _get_session():
    global _session
    if _session is None:
        _session = get_session()
    return _session


def inserer_conducteur(c):
    """Insère un conducteur dans Cassandra."""
    s = _get_session()
    s.execute("""
    INSERT INTO conducteur (
        conducteur_id, temps_reaction, chronotype, sensibilite_stress,
        agressivite, propension_risque, variabilite_vitesse,
        tolerance_fatigue, age, experience_conduite, type_vehicule
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        c["id"], c["temps_reaction"], c["chronotype"],
        c["sensibilite_stress"], c["agressivite"],
        c["propension_risque"], c["variabilite_vitesse"],
        c["tolerance_fatigue"], c["age"],
        c["experience_conduite"], c["type_vehicule"]
    ))
    return c["id"]


def inserer_session(conducteur_id):
    """Insère une session de conduite."""
    s = _get_session()
    session_id = uuid.uuid4()
    date = datetime.utcnow()

    s.execute("""
        INSERT INTO session_conduite (session_id, conducteur_id, date, score_risque)
        VALUES (%s, %s, %s, %s)
    """, (session_id, conducteur_id, date, 0.0))

    return session_id


def inserer_micro_evenements(session_id, events):
    """Insère une liste de micro-événements."""
    s = _get_session()
    for e in events:
        s.execute("""
        INSERT INTO micro_evenement (
            session_id, timestamp, type_evenement, intensite
        )
        VALUES (%s,%s,%s,%s)
        """, (session_id, e["timestamp"], e["type"], e["intensite"]))


def inserer_etat_emotionnel(session_id, etats):
    """Insère des états émotionnels pour une session."""
    s = _get_session()
    for e in etats:
        s.execute("""
        INSERT INTO etat_emotionnel (
            session_id, timestamp, charge_cognitive,
            frustration, vigilance, monotonie
        )
        VALUES (%s,%s,%s,%s,%s,%s)
        """, (
            session_id, e["timestamp"], e["charge_cognitive"],
            e["frustration"], e["vigilance"], e["monotonie"]
        ))


def inserer_environnement(session_id, envs):
    """Insère des conditions environnementales pour une session."""
    s = _get_session()
    for e in envs:
        s.execute("""
        INSERT INTO environnement (
            session_id, timestamp, type_route, trafic, meteo, visibilite
        )
        VALUES (%s,%s,%s,%s,%s,%s)
        """, (
            session_id, e["timestamp"], e["type_route"],
            e["trafic"], e["meteo"], e["visibilite"]
        ))


def mettre_a_jour_score_session(session_id, score_risque):
    """Met à jour le score de risque d'une session."""
    s = _get_session()
    s.execute("""
        UPDATE session_conduite SET score_risque = %s WHERE session_id = %s
    """, (score_risque, session_id))


def lire_conducteur(conducteur_id):
    """Lit les données d'un conducteur."""
    s = _get_session()
    rows = s.execute(
        "SELECT * FROM conducteur WHERE conducteur_id = %s",
        (conducteur_id,)
    )
    return rows.one() if rows else None


def lire_micro_evenements(session_id):
    """Lit les micro-événements d'une session."""
    s = _get_session()
    return list(s.execute(
        "SELECT * FROM micro_evenement WHERE session_id = %s",
        (session_id,)
    ))


def lire_etat_emotionnel(session_id):
    """Lit les états émotionnels d'une session."""
    s = _get_session()
    return list(s.execute(
        "SELECT * FROM etat_emotionnel WHERE session_id = %s",
        (session_id,)
    ))


def lire_environnement(session_id):
    """Lit les conditions environnementales d'une session."""
    s = _get_session()
    return list(s.execute(
        "SELECT * FROM environnement WHERE session_id = %s",
        (session_id,)
    ))