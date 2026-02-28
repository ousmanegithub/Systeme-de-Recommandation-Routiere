"""
Modèles Pydantic pour les conducteurs.
Les données sont stockées dans Cassandra (pas le Django ORM).
"""
from pydantic import BaseModel, Field
from typing import Optional
import uuid


class ProfilPhysiologique(BaseModel):
    temps_reaction: float = Field(..., ge=0.1, le=2.0, description="Temps de réaction en secondes")
    chronotype: str = Field(..., description="matinal ou nocturne")
    sensibilite_stress: float = Field(..., ge=0.0, le=1.0)


class HistoriqueComportemental(BaseModel):
    agressivite: float = Field(..., ge=0.0, le=1.0)
    propension_risque: float = Field(..., ge=0.0, le=1.0)
    variabilite_vitesse: float = Field(..., ge=0.0, le=1.0)
    tolerance_fatigue: float = Field(..., ge=0.0, le=1.0)


class Conducteur(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    age: int = Field(..., ge=16, le=100)
    experience_conduite: int = Field(..., ge=0, le=80)
    type_vehicule: str = Field(..., description="citadine, SUV, berline, etc.")
    profil_physio: ProfilPhysiologique
    historique: HistoriqueComportemental