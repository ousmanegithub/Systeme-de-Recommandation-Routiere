"""
Module d'écriture vers Redis.
Stocke les scores de risque et recommandations en temps réel.
"""
import json
from bases.redis.client import get_redis

_r = None


def _get_redis():
    global _r
    if _r is None:
        _r = get_redis()
    return _r


def maj_etat(conducteur_id, etat):
    """Met à jour l'état courant d'un conducteur."""
    r = _get_redis()
    r.set(f"conducteur:{conducteur_id}:etat_courant", etat)


def maj_score(conducteur_id, score):
    """Met à jour le score de risque d'un conducteur."""
    r = _get_redis()
    r.set(f"conducteur:{conducteur_id}:score_risque", str(round(score, 4)))


def maj_recommandation(conducteur_id, recommandation_dict):
    """Stocke la recommandation courante en JSON."""
    r = _get_redis()
    r.set(
        f"conducteur:{conducteur_id}:recommandation",
        json.dumps(recommandation_dict, ensure_ascii=False, default=str)
    )


def lire_score(conducteur_id):
    """Lit le score de risque courant."""
    r = _get_redis()
    val = r.get(f"conducteur:{conducteur_id}:score_risque")
    return float(val) if val else None


def lire_etat(conducteur_id):
    """Lit l'état courant."""
    r = _get_redis()
    return r.get(f"conducteur:{conducteur_id}:etat_courant")


def lire_recommandation(conducteur_id):
    """Lit la recommandation courante."""
    r = _get_redis()
    val = r.get(f"conducteur:{conducteur_id}:recommandation")
    return json.loads(val) if val else None