"""
Modèles Pydantic pour l'état émotionnel du conducteur.
Données stockées dans Cassandra.
"""
from pydantic import BaseModel, Field
from datetime import datetime


class EtatEmotionnel(BaseModel):
    session_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    charge_cognitive: float = Field(..., ge=0.0, le=1.0, description="Niveau de charge cognitive")
    frustration: float = Field(..., ge=0.0, le=1.0, description="Niveau de frustration")
    vigilance: float = Field(..., ge=0.0, le=1.0, description="Niveau de vigilance")
    monotonie: float = Field(..., ge=0.0, le=1.0, description="Niveau de monotonie ressentie")
    stress: float = Field(default=0.0, ge=0.0, le=1.0, description="Niveau de stress")
    fatigue: float = Field(default=0.0, ge=0.0, le=1.0, description="Niveau de fatigue")

    @property
    def score_emotionnel(self) -> float:
        """Score composite de l'état émotionnel (0=calme, 1=critique)."""
        return (
            self.charge_cognitive * 0.2
            + self.frustration * 0.2
            + (1 - self.vigilance) * 0.25
            + self.monotonie * 0.1
            + self.stress * 0.15
            + self.fatigue * 0.1
        )
