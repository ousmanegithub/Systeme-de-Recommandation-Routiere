"""
Modèles Pydantic pour la dynamique de conduite.
Micro-événements et sessions stockés dans Cassandra + Neo4j.
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
import uuid


class MicroEvenement(BaseModel):
    session_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    type_evenement: str = Field(
        ...,
        description="variation_trajectoire, distance_securite, distraction, "
                    "acceleration_agressive, freinage_tardif, depassement_risque"
    )
    intensite: float = Field(..., ge=0.0, le=1.0)


class SessionConduite(BaseModel):
    session_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    conducteur_id: str
    date: datetime = Field(default_factory=datetime.utcnow)
    score_risque: float = Field(default=0.0, ge=0.0, le=1.0)
    micro_evenements: List[MicroEvenement] = Field(default_factory=list)
