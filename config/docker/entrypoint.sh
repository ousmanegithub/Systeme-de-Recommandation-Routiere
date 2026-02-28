#!/bin/sh
set -e

echo "⏳ Attente Cassandra (30s)..."
sleep 30

echo "⏳ Attente Neo4j (15s)..."
sleep 15

echo "🔧 Initialisation Cassandra..."
python -c "from bases.cassandra.init import init_cassandra; init_cassandra()"

echo "🔧 Initialisation Neo4j..."
python -c "from bases.neo4j.init import init_neo4j; init_neo4j()"

echo "📊 Simulation de données..."
python services/ingestion/simulation_conduite.py

echo "🚀 Démarrage Django..."
python manage.py migrate --run-syncdb
python manage.py runserver 0.0.0.0:8000