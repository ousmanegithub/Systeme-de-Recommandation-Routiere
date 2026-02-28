"""
Générateurs de données simulées pour le système routier.
"""
import uuid
import random
import datetime


def generer_conducteur():
    """Génère un profil conducteur simulé."""
    return {
        "id": uuid.uuid4(),
        "temps_reaction": round(random.uniform(0.3, 1.5), 2),
        "chronotype": random.choice(["matinal", "nocturne"]),
        "sensibilite_stress": round(random.uniform(0, 1), 2),
        "agressivite": round(random.uniform(0, 1), 2),
        "propension_risque": round(random.uniform(0, 1), 2),
        "variabilite_vitesse": round(random.uniform(0, 1), 2),
        "tolerance_fatigue": round(random.uniform(0, 1), 2),
        "age": random.randint(18, 70),
        "experience_conduite": random.randint(1, 40),
        "type_vehicule": random.choice(["citadine", "SUV", "berline", "utilitaire"])
    }


def generer_session(conducteur_id):
    """Génère une session de conduite."""
    return {
        "id": uuid.uuid4(),
        "conducteur_id": conducteur_id,
        "date": datetime.datetime.utcnow()
    }


def generer_micro_evenements(n=10):
    """Génère une liste de micro-événements de conduite."""
    types_evenement = [
        "variation_trajectoire",
        "distance_securite",
        "distraction",
        "acceleration_agressive",
        "freinage_tardif",
        "depassement_risque"
    ]

    events = []
    base_time = datetime.datetime.utcnow()

    for i in range(n):
        events.append({
            "timestamp": base_time + datetime.timedelta(seconds=i * random.randint(5, 30)),
            "type": random.choice(types_evenement),
            "intensite": round(random.uniform(0.2, 1.0), 2)
        })

    return events


def generer_etat_emotionnel(n=5):
    """Génère des états émotionnels simulés."""
    etats = []
    base_time = datetime.datetime.utcnow()

    for i in range(n):
        etats.append({
            "timestamp": base_time + datetime.timedelta(minutes=i * 2),
            "charge_cognitive": round(random.uniform(0, 1), 2),
            "frustration": round(random.uniform(0, 1), 2),
            "vigilance": round(random.uniform(0.3, 1), 2),
            "monotonie": round(random.uniform(0, 1), 2),
        })

    return etats


def generer_environnement(n=5):
    """Génère des conditions environnementales simulées."""
    envs = []
    base_time = datetime.datetime.utcnow()

    for i in range(n):
        envs.append({
            "timestamp": base_time + datetime.timedelta(minutes=i * 2),
            "type_route": random.choice(["autoroute", "nationale", "urbaine", "rurale"]),
            "trafic": round(random.uniform(0, 1), 2),
            "meteo": random.choice(["ensoleille", "pluie", "neige", "brouillard", "nuit"]),
            "visibilite": round(random.uniform(0.2, 1), 2),
        })

    return envs