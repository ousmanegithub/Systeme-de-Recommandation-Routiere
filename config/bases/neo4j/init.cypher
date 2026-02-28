CREATE CONSTRAINT conducteur_id IF NOT EXISTS
FOR (c:Conducteur) REQUIRE c.id IS UNIQUE;

CREATE CONSTRAINT session_id IF NOT EXISTS
FOR (s:Session) REQUIRE s.id IS UNIQUE;

CREATE CONSTRAINT zone_id IF NOT EXISTS
FOR (z:Zone) REQUIRE z.id IS UNIQUE;

CREATE INDEX evenement_type IF NOT EXISTS
FOR (e:Evenement) ON (e.type);

CREATE INDEX risque_score IF NOT EXISTS
FOR (r:Risque) ON (r.score);