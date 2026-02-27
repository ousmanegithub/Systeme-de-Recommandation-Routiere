import uuid
import random
import datetime


def generer_conducteur():
    return {
        "id": uuid.uuid4(),
        "temps_reaction": random.uniform(0.3, 0.8),
        "chronotype": random.choice(["matinal", "nocturne"]),
        "sensibilite_stress": random.uniform(0, 1),
        "agressivite": random.uniform(0, 1),
        "propension_risque": random.uniform(0, 1),
        "variabilite_vitesse": random.uniform(0, 1),
        "tolerance_fatigue": random.uniform(0, 1),
        "age": random.randint(18, 70),
        "experience_conduite": random.randint(1, 40),
        "type_vehicule": random.choice(["citadine", "SUV", "berline"])
    }


def generer_session(conducteur_id):
    return {
        "id": uuid.uuid4(),
        "conducteur_id": conducteur_id,
        "date": datetime.datetime.now()
    }


def generer_micro_evenements(n=10):
    types_evenement = [
        "variation_trajectoire",
        "distance_securite",
        "distraction",
        "acceleration_agressive",
        "freinage_tardif",
        "depassement_risque"
    ]

    events = []

    for _ in range(n):
        events.append({
            "timestamp": datetime.datetime.now(),
            "type": random.choice(types_evenement),
            "intensite": random.uniform(0.2, 1.0)
        })

    return events