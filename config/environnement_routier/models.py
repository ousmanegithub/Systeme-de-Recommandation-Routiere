"""
Modèles Pydantic pour l'environnement routier.
Données contextuelles stockées dans Cassandra.
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class ConditionEnvironnement(BaseModel):
    session_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    type_route: str = Field(
        ...,
        description="autoroute, nationale, urbaine, rurale"
    )
    trafic: float = Field(..., ge=0.0, le=1.0, description="Densité du trafic (0=vide, 1=embouteillage)")
    meteo: str = Field(
        ...,
        description="ensoleille, pluie, neige, brouillard, nuit"
    )
    visibilite: float = Field(..., ge=0.0, le=1.0, description="Niveau de visibilité")
    luminosite: Optional[str] = Field(default="jour", description="jour, crepuscule, nuit")
    etat_chaussee: Optional[str] = Field(default="sec", description="sec, mouille, verglas")
