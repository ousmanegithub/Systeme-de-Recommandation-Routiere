"""
Modèles Pydantic pour les risques et recommandations.
Scores stockés dans Redis, relations dans Neo4j.
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
from enum import Enum


class NiveauRisque(str, Enum):
    FAIBLE = "faible"
    MODERE = "modere"
    ELEVE = "eleve"
    CRITIQUE = "critique"


class ScoreRisque(BaseModel):
    conducteur_id: str
    session_id: str
    score_global: float = Field(..., ge=0.0, le=1.0)
    score_comportemental: float = Field(default=0.0, ge=0.0, le=1.0)
    score_emotionnel: float = Field(default=0.0, ge=0.0, le=1.0)
    score_environnemental: float = Field(default=0.0, ge=0.0, le=1.0)
    niveau: NiveauRisque = NiveauRisque.FAIBLE
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class Recommandation(BaseModel):
    conducteur_id: str
    session_id: str
    score_risque: float
    niveau_risque: NiveauRisque
    messages: List[str] = Field(default_factory=list)
    actions: List[str] = Field(default_factory=list)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    urgence: bool = False
