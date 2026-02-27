from django.db import models
from pydantic import BaseModel

class ProfilPhysiologique(BaseModel):
    temps_reaction: float
    chronotype: str
    sensibilite_stress: float

class HistoriqueComportemental(BaseModel):
    agressivite: float
    propension_risque: float
    variabilite_vitesse: float
    tolerance_fatigue: float

class Conducteur(BaseModel):
    id: str
    profil_physio: ProfilPhysiologique
    historique: HistoriqueComportemental