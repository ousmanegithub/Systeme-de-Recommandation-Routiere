#!/bin/sh

echo " Attente Cassandra..."
sleep 25

echo " Attente Neo4j..."
sleep 15

echo " Initialisation Cassandra"
cqlsh cassandra_routier -f db/init.cql

echo " Initialisation Neo4j"
cypher-shell -a bolt://neo4j_routier:7687 -u neo4j -p password -f db/init.cypher

echo " Simulation données"
python services/ingestion/simulation_conduite.py

echo " Démarrage Django"
python manage.py runserver 0.0.0.0:8000