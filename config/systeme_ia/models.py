"""
Modèles pour le système IA.
Définit les structures de données pour l'analyse et la prédiction.
"""
from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from datetime import datetime


class AnalyseComportementale(BaseModel):
    """Résultat d'analyse comportementale d'une session."""
    session_id: str
    conducteur_id: str
    nb_evenements: int = 0
    evenements_critiques: int = 0
    intensite_moyenne: float = 0.0
    types_frequents: List[str] = Field(default_factory=list)
    score_comportemental: float = Field(default=0.0, ge=0.0, le=1.0)


class AnalyseSentiment(BaseModel):
    """Résultat d'analyse émotionnelle."""
    session_id: str
    etat_dominant: str = "neutre"
    score_emotionnel: float = Field(default=0.0, ge=0.0, le=1.0)
    alertes: List[str] = Field(default_factory=list)


class PredictionRisque(BaseModel):
    """Prédiction de risque par le modèle IA."""
    conducteur_id: str
    session_id: str
    score_predit: float = Field(..., ge=0.0, le=1.0)
    facteurs_risque: Dict[str, float] = Field(default_factory=dict)
    confiance: float = Field(default=0.5, ge=0.0, le=1.0)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
