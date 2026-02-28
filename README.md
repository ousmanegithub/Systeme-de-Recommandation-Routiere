# Système Intelligent de Recommandation Routière

Système intelligent local de recommandation préventive des automobilistes pour la réduction des accidents routiers.

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Cassandra   │     │    Neo4j     │     │    Redis     │
│ (historique) │     │  (graphe)    │     │ (temps réel) │
└──────┬───────┘     └──────┬───────┘     └──────┬───────┘
       │                    │                    │
       └────────────┬───────┘────────────────────┘
                    │
            ┌───────▼────────┐
            │   Django API   │
            │  + Moteur IA   │
            └────────────────┘
```

- **Cassandra** — Données comportementales, sessions, micro-événements, états émotionnels, environnement
- **Neo4j** — Relations conducteur → session → événements → risque → zone
- **Redis** — Scores de risque et recommandations en temps réel

## Prérequis

- Docker & Docker Compose

## Lancement

```bash
cd config
docker compose up --build
```

L'API est disponible sur **http://localhost:8000**

## Endpoints API

| Endpoint | Méthode | Description |
|----------|---------|-------------|
| `/` | GET | Racine API |
| `/api/conducteurs/` | GET | Générer conducteur aléatoire |
| `/api/conducteurs/creer/` | POST | Créer un conducteur |
| `/api/conducteurs/<id>/` | GET | Détail conducteur |
| `/api/conduite/session/<id>/` | POST | Créer une session |
| `/api/conduite/evenements/<id>/` | POST/GET | Micro-événements |
| `/api/environnement/<id>/` | POST/GET | Conditions routières |
| `/api/emotion/<id>/` | POST/GET | États émotionnels |
| `/api/risque/score/<id>/` | GET | Score risque temps réel |
| `/api/risque/recommandation/<id>/` | GET | Recommandation courante |
| `/api/ia/simulation/` | POST | Simulation complète |
| `/api/ia/analyse/comportement/` | POST | Analyse comportementale |
| `/api/ia/analyse/sentiment/` | POST | Analyse émotionnelle |
| `/api/ia/analyse/environnement/` | POST | Analyse environnementale |

## Stack technique

- **Python 3.12** / Django 5 / Django REST Framework
- **Apache Cassandra 4.1** — base colonnaire
- **Neo4j 5** — base orientée graphe
- **Redis 7** — cache temps réel
- **NumPy / scikit-learn** — moteur IA
- **Pydantic** — validation des modèles
- **Docker Compose** — orchestration 100 % locale

## Structure du projet

```
config/
├── bases/                  # Clients et init des bases NoSQL
│   ├── cassandra/
│   ├── neo4j/
│   └── redis/
├── conducteurs/            # App : profils conducteurs
├── dynamique_conduite/     # App : sessions et micro-événements
├── environnement_routier/  # App : contexte routier
├── etat_emotionnel/        # App : analyse émotionnelle
├── risque_recommandation/  # App : scores et recommandations
├── systeme_ia/             # App : moteur IA (engine.py)
├── services/ingestion/     # Générateurs et writers
├── config/                 # Configuration Django
├── docker/                 # Dockerfiles et entrypoint
└── docker-compose.yml
```

## Auteur

Projet NOSQL — M2 DSIA
