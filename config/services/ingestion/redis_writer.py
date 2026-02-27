import redis
import random

r = redis.Redis(host="redis", port=6379, decode_responses=True)


def maj_etat(conducteur_id):
    etat = random.choice([
        "fatigue_faible",
        "fatigue_moderee",
        "stress_eleve"
    ])

    r.set(f"conducteur:{conducteur_id}:etat_courant", etat)


def maj_score(conducteur_id):
    score = random.uniform(0, 1)
    r.set(f"conducteur:{conducteur_id}:score_risque", score)