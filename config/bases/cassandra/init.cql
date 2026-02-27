CREATE KEYSPACE IF NOT EXISTS systeme_routier
WITH replication = {
  'class': 'SimpleStrategy',
  'replication_factor': 1
};

USE systeme_routier;

CREATE TABLE IF NOT EXISTS conducteur (
    conducteur_id UUID PRIMARY KEY,
    temps_reaction FLOAT,
    chronotype TEXT,
    sensibilite_stress FLOAT,
    agressivite FLOAT,
    propension_risque FLOAT,
    variabilite_vitesse FLOAT,
    tolerance_fatigue FLOAT,
    age INT,
    experience_conduite INT,
    type_vehicule TEXT
);


CREATE TABLE IF NOT EXISTS session_conduite (
    session_id UUID PRIMARY KEY,
    conducteur_id UUID,
    date TIMESTAMP,
    score_risque FLOAT
);


CREATE TABLE IF NOT EXISTS micro_evenement (
    session_id UUID,
    timestamp TIMESTAMP,
    type_evenement TEXT,
    intensite FLOAT,
    PRIMARY KEY (session_id, timestamp)
);


CREATE TABLE IF NOT EXISTS etat_emotionnel (
    session_id UUID,
    timestamp TIMESTAMP,
    charge_cognitive FLOAT,
    frustration FLOAT,
    vigilance FLOAT,
    monotonie FLOAT,
    PRIMARY KEY (session_id, timestamp)
);


CREATE TABLE IF NOT EXISTS environnement (
    session_id UUID,
    timestamp TIMESTAMP,
    type_route TEXT,
    trafic FLOAT,
    meteo TEXT,
    visibilite FLOAT,
    PRIMARY KEY (session_id, timestamp)
);
