"""
Moteur IA du système de recommandation routière.

Analyse les comportements de conduite, les états émotionnels et le contexte
routier pour calculer un score de risque et générer des recommandations
préventives personnalisées.
"""
import numpy as np
from typing import List, Dict, Any, Optional
from datetime import datetime


# ═══════════════════════════════════════════════════════════
# 1. ANALYSE COMPORTEMENTALE
# ═══════════════════════════════════════════════════════════

# Poids de dangerosité par type d'événement
POIDS_EVENEMENTS = {
    "variation_trajectoire": 0.6,
    "distance_securite": 0.8,
    "distraction": 0.9,
    "acceleration_agressive": 0.7,
    "freinage_tardif": 0.85,
    "depassement_risque": 0.95,
}


def analyser_comportement(evenements: List[Dict]) -> Dict[str, Any]:
    """
    Analyse les micro-événements d'une session de conduite.

    Retourne un score comportemental entre 0 (sûr) et 1 (dangereux).
    """
    if not evenements:
        return {
            "score_comportemental": 0.0,
            "nb_evenements": 0,
            "evenements_critiques": 0,
            "intensite_moyenne": 0.0,
            "types_frequents": [],
        }

    intensites = [e["intensite"] for e in evenements]
    types = [e["type"] for e in evenements]

    # Événements critiques = intensité > 0.7
    critiques = [e for e in evenements if e["intensite"] > 0.7]

    # Score pondéré par type et intensité
    scores_ponderes = []
    for e in evenements:
        poids = POIDS_EVENEMENTS.get(e["type"], 0.5)
        scores_ponderes.append(e["intensite"] * poids)

    score = float(np.clip(np.mean(scores_ponderes) * 1.2, 0, 1))

    # Bonus de risque si beaucoup d'événements critiques
    ratio_critiques = len(critiques) / len(evenements)
    score = float(np.clip(score + ratio_critiques * 0.15, 0, 1))

    # Types les plus fréquents
    from collections import Counter
    freq = Counter(types).most_common(3)

    return {
        "score_comportemental": round(score, 4),
        "nb_evenements": len(evenements),
        "evenements_critiques": len(critiques),
        "intensite_moyenne": round(float(np.mean(intensites)), 4),
        "types_frequents": [t for t, _ in freq],
    }


# ═══════════════════════════════════════════════════════════
# 2. ANALYSE ÉMOTIONNELLE (SENTIMENT)
# ═══════════════════════════════════════════════════════════

def analyser_sentiment(etats: List[Dict]) -> Dict[str, Any]:
    """
    Analyse l'état émotionnel à partir des mesures de la session.

    Retourne un score émotionnel entre 0 (calme) et 1 (critique).
    """
    if not etats:
        return {
            "score_emotionnel": 0.0,
            "etat_dominant": "neutre",
            "alertes": [],
        }

    charges = [e["charge_cognitive"] for e in etats]
    frustrations = [e["frustration"] for e in etats]
    vigilances = [e["vigilance"] for e in etats]
    monotonies = [e["monotonie"] for e in etats]

    # Score composite pondéré
    score = (
        np.mean(charges) * 0.25
        + np.mean(frustrations) * 0.25
        + (1 - np.mean(vigilances)) * 0.30
        + np.mean(monotonies) * 0.20
    )
    score = float(np.clip(score, 0, 1))

    # Déterminer l'état dominant
    alertes = []
    if np.mean(vigilances) < 0.3:
        alertes.append("vigilance_critique")
    if np.mean(frustrations) > 0.7:
        alertes.append("frustration_elevee")
    if np.mean(charges) > 0.7:
        alertes.append("surcharge_cognitive")
    if np.mean(monotonies) > 0.8:
        alertes.append("monotonie_dangereuse")

    etat_dominant = "neutre"
    if score > 0.7:
        etat_dominant = "critique"
    elif score > 0.5:
        etat_dominant = "stress"
    elif score > 0.3:
        etat_dominant = "vigilance_reduite"

    return {
        "score_emotionnel": round(score, 4),
        "etat_dominant": etat_dominant,
        "alertes": alertes,
    }


# ═══════════════════════════════════════════════════════════
# 3. ANALYSE ENVIRONNEMENTALE
# ═══════════════════════════════════════════════════════════

POIDS_METEO = {
    "ensoleille": 0.0,
    "pluie": 0.4,
    "neige": 0.7,
    "brouillard": 0.6,
    "nuit": 0.3,
}

POIDS_ROUTE = {
    "autoroute": 0.3,
    "nationale": 0.4,
    "urbaine": 0.5,
    "rurale": 0.6,
}


def analyser_environnement(envs: List[Dict]) -> Dict[str, Any]:
    """
    Analyse les conditions environnementales de la session.

    Retourne un score environnemental entre 0 (favorable) et 1 (défavorable).
    """
    if not envs:
        return {
            "score_environnemental": 0.0,
            "conditions_defavorables": [],
        }

    scores = []
    conditions_defavorables = []

    for e in envs:
        meteo_score = POIDS_METEO.get(e.get("meteo", "ensoleille"), 0.2)
        route_score = POIDS_ROUTE.get(e.get("type_route", "urbaine"), 0.4)
        trafic_score = e.get("trafic", 0.5)
        visibilite_penalty = 1 - e.get("visibilite", 0.8)

        env_score = (
            meteo_score * 0.30
            + route_score * 0.20
            + trafic_score * 0.25
            + visibilite_penalty * 0.25
        )
        scores.append(env_score)

        if meteo_score > 0.5:
            conditions_defavorables.append(f"meteo_{e.get('meteo', 'inconnue')}")
        if visibilite_penalty > 0.5:
            conditions_defavorables.append("faible_visibilite")
        if trafic_score > 0.7:
            conditions_defavorables.append("trafic_dense")

    score = float(np.clip(np.mean(scores), 0, 1))

    return {
        "score_environnemental": round(score, 4),
        "conditions_defavorables": list(set(conditions_defavorables)),
    }


# ═══════════════════════════════════════════════════════════
# 4. CALCUL DU SCORE DE RISQUE GLOBAL
# ═══════════════════════════════════════════════════════════

def calculer_score_risque(
    conducteur: Dict,
    evenements: List[Dict],
    etats: List[Dict],
    envs: List[Dict],
) -> Dict[str, Any]:
    """
    Calcule le score de risque global d'une session.

    Combine les analyses comportementale, émotionnelle et environnementale
    avec le profil du conducteur.
    """
    analyse_comp = analyser_comportement(evenements)
    analyse_emo = analyser_sentiment(etats)
    analyse_env = analyser_environnement(envs)

    # Facteurs du profil conducteur
    facteur_profil = 0.0
    if conducteur:
        # Conducteurs jeunes ou très âgés = plus de risque
        age = conducteur.get("age", 35)
        if age < 25:
            facteur_profil += 0.1
        elif age > 65:
            facteur_profil += 0.08

        # Faible expérience = plus de risque
        exp = conducteur.get("experience_conduite", 10)
        if exp < 3:
            facteur_profil += 0.12
        elif exp < 5:
            facteur_profil += 0.05

        # Propension au risque et agressivité
        facteur_profil += conducteur.get("propension_risque", 0.5) * 0.1
        facteur_profil += conducteur.get("agressivite", 0.5) * 0.08

    facteur_profil = float(np.clip(facteur_profil, 0, 0.3))

    # Score global pondéré
    score_global = (
        analyse_comp["score_comportemental"] * 0.35
        + analyse_emo["score_emotionnel"] * 0.25
        + analyse_env["score_environnemental"] * 0.20
        + facteur_profil * 0.20
    )
    score_global = float(np.clip(score_global, 0, 1))

    # Déterminer le niveau de risque
    if score_global >= 0.75:
        niveau = "critique"
    elif score_global >= 0.50:
        niveau = "eleve"
    elif score_global >= 0.30:
        niveau = "modere"
    else:
        niveau = "faible"

    return {
        "score_global": round(score_global, 4),
        "score_comportemental": analyse_comp["score_comportemental"],
        "score_emotionnel": analyse_emo["score_emotionnel"],
        "score_environnemental": analyse_env["score_environnemental"],
        "facteur_profil": round(facteur_profil, 4),
        "niveau": niveau,
        "details_comportement": analyse_comp,
        "details_emotion": analyse_emo,
        "details_environnement": analyse_env,
    }


# ═══════════════════════════════════════════════════════════
# 5. GÉNÉRATION DE RECOMMANDATIONS PRÉVENTIVES
# ═══════════════════════════════════════════════════════════

RECOMMANDATIONS = {
    "vigilance_critique": {
        "message": "⚠️ Votre vigilance est très basse. Faites une pause immédiatement.",
        "action": "pause_immediate",
    },
    "frustration_elevee": {
        "message": "Niveau de frustration élevé détecté. Respirez profondément et ralentissez.",
        "action": "reduire_vitesse",
    },
    "surcharge_cognitive": {
        "message": "Surcharge cognitive détectée. Évitez les distractions.",
        "action": "desactiver_distractions",
    },
    "monotonie_dangereuse": {
        "message": "Conduite monotone prolongée. Changez de route ou faites une pause.",
        "action": "pause_courte",
    },
    "distraction": {
        "message": "Distractions fréquentes détectées. Rangez votre téléphone.",
        "action": "ranger_telephone",
    },
    "freinage_tardif": {
        "message": "Freinages tardifs détectés. Augmentez la distance de sécurité.",
        "action": "augmenter_distance",
    },
    "acceleration_agressive": {
        "message": "Conduite agressive détectée. Modérez votre accélération.",
        "action": "conduite_souple",
    },
    "depassement_risque": {
        "message": "Dépassements à risque détectés. Soyez plus prudent.",
        "action": "eviter_depassements",
    },
    "faible_visibilite": {
        "message": "Visibilité réduite. Allumez vos feux et réduisez la vitesse.",
        "action": "allumer_feux",
    },
    "trafic_dense": {
        "message": "Trafic dense. Restez calme et maintenez les distances.",
        "action": "distances_securite",
    },
    "meteo_pluie": {
        "message": "Pluie détectée. Réduisez la vitesse et augmentez les distances.",
        "action": "conduite_pluie",
    },
    "meteo_neige": {
        "message": "⚠️ Neige détectée. Conduite très prudente requise.",
        "action": "conduite_neige",
    },
    "meteo_brouillard": {
        "message": "⚠️ Brouillard. Utilisez les feux de brouillard, vitesse très réduite.",
        "action": "conduite_brouillard",
    },
}


def generer_recommandation(
    conducteur_id: str,
    session_id: str,
    score_result: Dict,
    evenements: List[Dict],
    etats: List[Dict],
    envs: List[Dict],
) -> Dict[str, Any]:
    """
    Génère des recommandations préventives basées sur l'analyse de risque.
    """
    messages = []
    actions = []
    urgence = False

    niveau = score_result.get("niveau", "faible")

    # Recommandations basées sur les alertes émotionnelles
    alertes = score_result.get("details_emotion", {}).get("alertes", [])
    for alerte in alertes:
        if alerte in RECOMMANDATIONS:
            rec = RECOMMANDATIONS[alerte]
            messages.append(rec["message"])
            actions.append(rec["action"])
            if alerte == "vigilance_critique":
                urgence = True

    # Recommandations basées sur les types d'événements fréquents
    types_freq = score_result.get("details_comportement", {}).get("types_frequents", [])
    for t in types_freq:
        if t in RECOMMANDATIONS:
            rec = RECOMMANDATIONS[t]
            if rec["message"] not in messages:
                messages.append(rec["message"])
                actions.append(rec["action"])

    # Recommandations basées sur l'environnement
    cond_defav = score_result.get("details_environnement", {}).get("conditions_defavorables", [])
    for cond in cond_defav:
        if cond in RECOMMANDATIONS:
            rec = RECOMMANDATIONS[cond]
            if rec["message"] not in messages:
                messages.append(rec["message"])
                actions.append(rec["action"])

    # Recommandation générale selon le niveau de risque
    if niveau == "critique":
        urgence = True
        msg_general = "🚨 RISQUE CRITIQUE : Arrêtez-vous dès que possible en sécurité."
        if msg_general not in messages:
            messages.insert(0, msg_general)
            actions.insert(0, "arret_urgence")
    elif niveau == "eleve":
        msg_general = "⚠️ Risque élevé : Redoublez de prudence et envisagez une pause."
        if msg_general not in messages:
            messages.insert(0, msg_general)
            actions.insert(0, "pause_recommandee")
    elif niveau == "modere":
        msg_general = "Risque modéré : Restez attentif et appliquez les conseils ci-dessous."
        if msg_general not in messages:
            messages.insert(0, msg_general)

    # Si aucune recommandation spécifique
    if not messages:
        messages.append("✅ Conditions de conduite favorables. Continuez prudemment.")

    return {
        "conducteur_id": str(conducteur_id),
        "session_id": str(session_id),
        "score_risque": score_result.get("score_global", 0.0),
        "niveau_risque": niveau,
        "messages": messages,
        "actions": actions,
        "urgence": urgence,
        "timestamp": datetime.utcnow().isoformat(),
    }
